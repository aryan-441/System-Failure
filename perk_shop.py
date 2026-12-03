"""Persistent credits and single-run upgrades for Arcade."""
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

import pygame
from settings import WIDTH, HEIGHT, FPS

SAVE_PATH = Path(__file__).with_name('perk_shop.json')

PERKS = (
    {'id': 'hull', 'name': 'Reinforced Hull', 'cost': 120, 'description': '+1 maximum health.'},
    {'id': 'loader', 'name': 'Quick Loader', 'cost': 180, 'description': '15% shorter delay between shots.'},
    {'id': 'thrusters', 'name': 'Vector Thrusters', 'cost': 160, 'description': 'Move 12% faster.'},
    {'id': 'pulse', 'name': 'Pulse Rounds', 'cost': 220, 'description': 'Player shots deal +1 damage.'},
    {'id': 'aegis', 'name': 'Aegis Shield', 'cost': 260, 'description': 'Blocks a hit, then recharges in 30 sec.'},
    {'id': 'singularity', 'name': 'Singularity Rounds', 'cost': 250, 'description': 'Shots pierce through two extra enemies.'},
)


PERKS_BY_ID = {perk['id']: perk for perk in PERKS}


def load_save():
    try:
        data = json.loads(SAVE_PATH.read_text(encoding='utf-8'))
        if not isinstance(data, dict):
            raise ValueError('Invalid perk save')
        credits = data.get('credits', 0)
        if type(credits) is not int or credits < 0:
            raise ValueError('Invalid perk save')
        inventory = data.get('inventory')
        if isinstance(inventory, dict):
            inventory = {key: count for key, count in inventory.items()
                         if key in PERKS_BY_ID and type(count) is int and count > 0}
        else:
            owned = data.get('owned', [])
            inventory = {}
            if isinstance(owned, list):
                inventory = {key: 1 for key in owned if isinstance(key, str) and key in PERKS_BY_ID}
        selected = data.get('selected')
        if not isinstance(selected, str) or selected not in inventory:
            selected = None
        return {'credits': credits, 'inventory': inventory, 'selected': selected}
    except (OSError, ValueError):
        return {'credits': 0, 'inventory': {}, 'selected': None}


def save(data):
    temporary_path = None
    try:
        with NamedTemporaryFile(mode='w', dir=SAVE_PATH.parent, encoding='utf-8', delete=False) as file:
            temporary_path = Path(file.name)
            json.dump({key: data[key] for key in ('credits', 'inventory', 'selected')}, file, indent=2, sort_keys=True)
        temporary_path.replace(SAVE_PATH)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def award(data, amount):
    # Keep earned credits in memory if writing fails so the next save can retry.
    if amount <= 0:
        return
    data['credits'] += amount
    data['save_pending'] = True
    flush_credits(data)


def flush_credits(data):
    if data.get('save_pending'):
        try:
            save(data)
        except OSError:
            return
        data['save_pending'] = False


def purchase(data, perk):
    if data['credits'] < perk['cost']:
        return False
    inventory = data['inventory'].copy()
    inventory[perk['id']] = inventory.get(perk['id'], 0) + 1
    updated = dict(data, credits=data['credits'] - perk['cost'], inventory=inventory, selected=perk['id'])
    save(updated)
    data.update(updated, save_pending=False)
    return True


def select_perk(data, perk_id):
    if perk_id not in data['inventory']:
        return False
    selected = None if data['selected'] == perk_id else perk_id
    updated = dict(data, selected=selected)
    save(updated)
    data.update(updated, save_pending=False)
    return True


def take_run_perks(data):
    """Use one copy of the selected perk, leaving the rest of the inventory intact."""
    selected = data['selected']
    if selected is None:
        return set()
    inventory = data['inventory'].copy()
    inventory[selected] -= 1
    if inventory[selected] == 0:
        del inventory[selected]
    updated = dict(data, inventory=inventory, selected=None)
    save(updated)
    data.update(updated, save_pending=False)
    return {selected}


def draw_perk_icon(surface, center, perk_id, color):
    """Draw a compact, perk-specific badge without needing extra image files."""
    x, y = center
    pygame.draw.circle(surface, (17, 34, 51), center, 24)
    pygame.draw.circle(surface, color, center, 24, 2)
    if perk_id == 'hull':
        pygame.draw.polygon(surface, color, [(x, y - 14), (x + 12, y - 8), (x + 10, y + 7), (x, y + 15), (x - 10, y + 7), (x - 12, y - 8)], 3)
    elif perk_id == 'singularity':
        pygame.draw.circle(surface, color, center, 5, 2)
        pygame.draw.circle(surface, color, center, 13, 2)
        pygame.draw.circle(surface, color, center, 20, 1)
    elif perk_id in ('loader', 'thrusters'):
        pygame.draw.polygon(surface, color, [(x + 3, y - 15), (x - 9, y + 1), (x - 1, y + 1), (x - 4, y + 14), (x + 10, y - 4), (x + 2, y - 4)])
    elif perk_id == 'pulse':
        pygame.draw.circle(surface, color, center, 12, 2)
        pygame.draw.circle(surface, color, center, 5)
    else:
        pygame.draw.polygon(surface, color, [(x, y - 14), (x + 13, y - 7), (x + 13, y + 7), (x, y + 14), (x - 13, y + 7), (x - 13, y - 7)], 3)
        pygame.draw.circle(surface, color, center, 4)


def wrap_card_description(text, font, max_width):
    lines = []
    line = ''
    for word in text.split():
        candidate = f'{line} {word}'.strip()
        if line and font.size(candidate)[0] > max_width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


def open_perk_shop(screen, clock, background, shop_data, inventory=False):
    """Show the shop or inventory in the same clickable two-row card grid."""
    title_font = pygame.font.Font(None, 48)
    balance_font = pygame.font.Font(None, 24)
    name_font = pygame.font.Font(None, 22)
    detail_font = pygame.font.Font(None, 17)
    footer_font = pygame.font.Font(None, 20)
    previous_cursor = pygame.mouse.set_visible(True)
    card_width, card_height = 244, 178
    card_gap_x, card_gap_y = 14, 14
    grid_columns = 3
    grid_width = grid_columns * card_width + (grid_columns - 1) * card_gap_x
    start_x = (WIDTH - grid_width) // 2
    start_y = 102
    cards = [
        pygame.Rect(start_x + (index % grid_columns) * (card_width + card_gap_x),
                    start_y + (index // grid_columns) * (card_height + card_gap_y),
                    card_width, card_height)
        for index in range(len(PERKS))
    ]
    accent = (104, 227, 207)
    switch_rect = pygame.Rect(start_x, 62, 160, 30)
    flush_credits(shop_data)
    status = 'Earned credits are waiting to save' if shop_data.get('save_pending') else ''
    try:
        while True:
            background.update(min(clock.tick(FPS) / 1000, 0.05))
            pointer = pygame.mouse.get_pos()
            while (event := pygame.event.poll()).type != pygame.NOEVENT:
                chosen = None
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return True
                    if event.key in (pygame.K_p, pygame.K_i):
                        inventory = event.key == pygame.K_i
                        status = ''
                    if pygame.K_1 <= event.key < pygame.K_1 + len(PERKS):
                        chosen = event.key - pygame.K_1
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if switch_rect.collidepoint(event.pos):
                        inventory = not inventory
                        status = ''
                        continue
                    for index, card in enumerate(cards):
                        if card.collidepoint(event.pos):
                            chosen = index
                            break
                if chosen is not None:
                    perk = PERKS[chosen]
                    try:
                        if inventory:
                            if select_perk(shop_data, perk['id']):
                                status = (f"{perk['name']} selected for your next run"
                                          if shop_data['selected'] else 'Selection cleared')
                            else:
                                status = 'Buy this perk in the shop first'
                        elif purchase(shop_data, perk):
                            status = f"{perk['name']} equipped for your next Arcade run."
                        else:
                            status = 'Earn more credits in Arcade to buy this perk'
                    except OSError:
                        status = 'Could not save this change. Please try again.'

            screen.fill((7, 13, 25))
            background.draw(screen)
            title = title_font.render('PERK INVENTORY' if inventory else 'PERK SHOP', True, (231, 246, 255))
            screen.blit(title, title.get_rect(center=(WIDTH // 2, 33)))
            pygame.draw.line(screen, accent, (WIDTH // 2 - 80, 57), (WIDTH // 2 + 80, 57), 2)
            balance_text = balance_font.render(f"CREDITS  {shop_data['credits']}", True, (255, 220, 90))
            balance_rect = pygame.Rect(0, 0, balance_text.get_width() + 28, 30)
            balance_rect.center = (WIDTH // 2, 77)
            pygame.draw.rect(screen, (17, 31, 46), balance_rect)
            pygame.draw.rect(screen, (125, 98, 42), balance_rect, 1)
            screen.blit(balance_text, balance_text.get_rect(center=balance_rect.center))

            pygame.draw.rect(screen, (29, 48, 66), switch_rect)
            switch = balance_font.render('Shop [P]' if inventory else 'Inventory [I]', True, accent)
            screen.blit(switch, switch.get_rect(center=switch_rect.center))

            for index, (rect, perk) in enumerate(zip(cards, PERKS)):
                count = shop_data['inventory'].get(perk['id'], 0)
                selected = shop_data['selected'] == perk['id']
                hover = rect.collidepoint(pointer)
                available = count > 0 if inventory else shop_data['credits'] >= perk['cost']
                border = accent if selected else (255, 220, 90) if hover and available else (70, 94, 119)
                fill = (16, 49, 55) if selected else (20, 34, 50) if hover else (12, 24, 39)
                pygame.draw.rect(screen, fill, rect)
                pygame.draw.rect(screen, border, rect, 2 if hover or selected else 1)
                key = str(index + 1)
                key_badge = pygame.Rect(rect.x + 8, rect.y + 8, 22, 20)
                pygame.draw.rect(screen, (29, 48, 66), key_badge)
                key_text = detail_font.render(key, True, (213, 230, 241))
                screen.blit(key_text, key_text.get_rect(center=key_badge.center))
                draw_perk_icon(screen, (rect.centerx, rect.y + 46), perk['id'], border)

                name = name_font.render(perk['name'], True, (237, 246, 252))
                screen.blit(name, name.get_rect(center=(rect.centerx, rect.y + 82)))
                for line_index, line in enumerate(wrap_card_description(perk['description'], detail_font, card_width - 20)):
                    description = detail_font.render(line, True, (173, 194, 211))
                    screen.blit(description, description.get_rect(center=(rect.centerx, rect.y + 105 + line_index * 17)))

                if inventory:
                    price_text = f'SELECTED  ({count})' if selected else f'IN STOCK  {count}'
                else:
                    price_text = f"{perk['cost']} CR  |  OWNED {count}"
                price_color = accent if selected else (255, 220, 90) if available else (141, 151, 164)
                price = balance_font.render(price_text, True, price_color)
                screen.blit(price, price.get_rect(center=(rect.centerx, rect.bottom - 17)))

            selected = PERKS_BY_ID.get(shop_data['selected'])
            next_perk = selected['name'] if selected else 'None selected'
            feedback = footer_font.render(status or f'Next Arcade run: {next_perk}', True, (255, 220, 90))
            screen.blit(feedback, feedback.get_rect(center=(WIDTH // 2, 490)))
            mode_notice = footer_font.render('Perks only apply to Arcade Mode', True, accent)
            screen.blit(mode_notice, mode_notice.get_rect(center=(WIDTH // 2, HEIGHT - 32)))
            controls = ('Click or press 1–6 to select or clear a perk' if inventory
                        else 'Click or press 1–6 to buy a perk')
            hint = footer_font.render(f'{controls}     •     Esc: Back', True, (183, 204, 222))
            screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT - 13)))
            pygame.display.flip()
    finally:
        pygame.mouse.set_visible(previous_cursor)
