# System-Failure

**[Play System Failure on itch.io](https://systemfailuregame.itch.io/home)**

System-Failure is a unique space-shooter game produced for the Haven Pune GameJam (now improved for Hack Club Harvest).

It is a 2D arcade game where the player controls a spaceship and has to defeat increasingly difficult waves of enemies. The user is constrained by finite health points and limited ammunition.

As time progresses, the spaceship encounters a plethora of random malfunctions, including reversed system controls, overheating weapons, or a weakened shield. The player must adapt to these challenges and 'bounce back', trying to achieve the highest possible score.

The game includes two distinct modes: Story Mode and Arcade Mode.

## Game Modes

### 1. Story Mode:
Story mode follows a spaceship pilot trying to survive an assault by a powerful enemy fleet. The fleet consists of numerous distinct spacecraft, including specialised combatants like rangers, bombers, and interceptors to formidable enemies known as Adaptive Cores. These ships track player movement and use this information to make strategic decisions. 

The campaign begins with the player encountering an Adaptive Core complemented by several hostile spacecraft. The player is overwhelmed and their spaceship is destroyed, leaving behind only the cockpit. With several imperative ship components being scattered in the abyss of space, the ship begins experiencing System Failures. The player must begin collecting ship parts to rebuild their ship while continuing to defend themselves against progressively more dangerous attacks.

After defeating each of the six waves, the spaceship gradually gets reconstructed. After all six components have been recovered, the Adaptive Core returns with an army. However, this encounter is no longer merely a matter of survival. The Adaptive Core begins analysing the player's movements, using this information to anticipate their actions. As the battle progresses, it adopts increasingly aggressive combat strategies, eventually entering Fury Mode.

During Fury Mode, the player encounters three specialised minibosses: Blink, Barrage and Flicker. Each possesses distinct combat capabilities and drops a unique component upon defeat. These components grant the player additional abilities, which prove useful in the battles that follow.

Upon defeating the Adaptive Core, the player is given a brief moment of respite. However, this victory is short-lived. Two additional Adaptive Cores arrive, ambushing the player and destroying their spaceship once again. The three cores subsequently combine with the spaceship's scattered wreckage to form **The Collector**: the final boss with periodic shields, changing attack patterns, and plenty of HP.

The player must confront The Collector while operating an inherently damaged spacecraft and overcoming different System Failures. With the collector defeated, a docking station becomes accessible. After everything the pilot has endured, his resilience has paid off, and he can finally return home.

### Arcade Mode:
The primary goal of Arcade Mode is for the player to achieve the highest possible High Score. Enemies continuously spawn, gradually increasing in frequency. The player must defeat them while managing limited ammo, avoiding damage, and adapting to changing System Failures.

*Key Features*:
1. Endless survival gameplay.
2. Multiple enemy variants with different speeds, movement patterns, attacks, and health.
3. Nine possible System Failures.
4. Limited ammunition with supplements for defeating enemies.
5. Three selectable difficulty levels.
6. Locally saved high scores for each difficulty.
7. A credit system for purchasing combat perks.



## FEATURES:

### 1. Random Malfunctions:

   (I) Reversed Controls: The players' movement binds are reversed in function.
   
   (II)Recoil: The spaceship experiences recoil after shooting.
   
   (III) Damaged Thrusters: Movement speed is halved.
   
   (IV) Shield Malfunction: The player is twice as susceptible to enemy attacks.
   
   (V) Weapon Overheating: The weapon accumulates heat and temporarily stops working.
   
   (VI) Engine Stalling: The spaceship's engine stops working temporarily.
   
   (VII) Targeting Glitch: Bullets deviate from their original trajectory.
   
   (VIII) Engine Drift: The spaceship drifts arbitrarily.
   
   (IX) Reactor Instability: Random bursts of energy push the ship off course.

### 2. Controls:

   (I) W A S D / ARROW KEYS: Spaceship movement.
   (II) Left Click: Shooting.
   (III) Mouse: Aiming.
   (IV) R: Restarting the game once over.
   (V) Space: Activates Rift Drive once acquired in Story Mode.
   (VI) Q: Activates Phase Cloak once acquired in Story Mode.

### 3. Limited Ammunition:

 Ammunition is limited, with differing maximum bullet caps, starting bullets, and bullets earned per kill depending on game mode and difficulty. One bullet is consumed per shot. An additional recovery mechanism prevents the player from becoming inherently defenceless. They are granted 3 extra bullets- just enough to defeat one more enemy, granting them bonus ammo for killing said enemy.

### 4. Progressing Enemy Difficulty:

  The game uses a dynamic enemy spawning system- enemies spawn at different edges of the map and move towards the player's spaceship. The spawn rate of enemies increases linearly as the game goes on. A health bar reflects how many shots are required to defeat enemies 

   The game has several enemy variants, each possessing a different combat strategy.

| Enemy | Health | Behaviour |
|---|---:|---|
| Normal | 3 HP | Standard enemy that incessantly pursues the player. |
| Interceptor | 2 HP | Small, fast-moving enemy designed to close distances quickly. |
| Ranger | 2 HP | Maintains its distance and attacks using ranged projectiles. |
| Bomber | 1 HP | Fast-moving enemy that inflicts increased damage upon collision. |
| Tank | 6 HP | Large, slow-moving enemy with significantly increased durability. |
| Blink | Varies by difficulty | A specialised miniboss capable of rapidly repositioning itself, making its movements difficult to anticipate. |
| Barrage | Varies by difficulty | A heavily armoured miniboss that attacks using concentrated bursts of projectiles. |
| Flicker | Varies by difficulty | A miniboss capable of temporarily phasing out, making it considerably more difficult to hit. |

Story Mode additionally features three specialised minibosses, the Adaptive Cores and The Collector, all possessing distinct combat mechanics.

### Story Mode Upgrades:

During the Adaptive Core encounter, defeating specialised minibosses allows the player to recover additional ship components. Each component grants a distinct combat ability.

| Upgrade | Obtained From | Effect |
|---|---|---|
| Rift Drive | Blink | Allows the spaceship to perform a rapid dash, covering a distance of approximately 170 pixels. Activated using Space, with a cooldown of 5.5 seconds. |
| Siege Cannon | Barrage | Allows projectiles to pierce two additional enemies. |
| Phase Cloak | Flicker | Temporarily renders the spaceship invulnerable for 1.8 seconds. Activated using Q, with a cooldown of 10 seconds. |

Unlike the purchasable perks available in Arcade Mode, these upgrades are obtained through Story Mode progression and are intended to assist the player in overcoming the final encounters.

### 5. Player Health

   The player's spaceship begins with 5 health points. Whenever an enemy collides with the spaceship, the player loses one health point. A short cooldown prevents enemies from inflicting repeated damage every frame.
   However, during a Shield Malfunction, collisions inflict two points of damage instead. When damage occurs, visual effects indicate the impact, including red particles, screen shake and a floating damage indicator displaying the amount of health lost.
   Once the player's health reaches zero, the game ends.

### 6. Audio and Visual Effects:

   A plethora of audio-visual effects have been integrated with this project to create an immersive, arcade-type experience, including the following:

  (I) Continuously scrolling space backgrounds with smooth fading transitions.

  (II) Animated stars creating a sense of depth.
  
  (III) Spaceship sprites for players, enemies and bosses.
  
  (IV) Laser bullets and muzzle flashes.
  
  (V) Enemy hit flashes and explosion particles.
  
  (VI) Smoke effects when weapons overheat.
  
  (VII) Screen shake and floating damage indicators.
  
  (VIII) Animated warnings when system malfunctions occur.
  
  (IX) Arcade sound effects for shooting, collisions, explosions, overheating, system warnings game over, etc.

  (X) Boss shield effects for Adaptive Cores and The Collector.

  (XI) The Collector's formation sequence.

  (XII) Custom HUDs (Heads-up Display) for Arcade and Story modes.


## Difficulty Levels

| Setting | Easy | Medium | Hard |
|---|---:|---:|---:|
| Starting Health | 7 HP | 6 HP | 5 HP |
| Starting Ammunition | 20 | 18 | 16 |
| Maximum Ammunition | 20 | 18 | 16 |
| Ammunition per Regular Kill | 5 | 3 | 3 |
| Maximum Active Arcade Enemies | 5 | 6 | 8 |

Difficulty also affects enemy spawn rates, weapon cooling, movement penalties and other gameplay parameters.


## Menus

| Control | Action |
|---|---|
| S | Select Story Mode |
| A | Select Arcade Mode |
| 1 / 2 / 3 | Select Easy / Medium / Hard difficulty |
| Enter | Select default difficulty |
| P | Open Perk Shop |
| I | Open Perk Inventory |
| Esc | Return to the previous menu |


## Perk Shop

Arcade Mode includes a credit-based perk system that allows players to purchase upgrades for future runs. Players earn credits by defeating enemies, which can then be spent on upgrades to improve their spaceship's combat capabilities.

Players earn:
- **10 credits** for defeating a regular enemy.
- **20 credits** for defeating a Tank.

### Available Perks

| Perk | Cost | Effect |
|---|---:|---|
| Reinforced Hull | 120 CR | Increases maximum health by 1. |
| Quick Loader | 180 CR | Reduces the delay between shots by 15%. |
| Vector Thrusters | 160 CR | Increases movement speed by 12%. |
| Pulse Rounds | 220 CR | Increases projectile damage by 1. |
| Aegis Shield | 260 CR | Blocks incoming damage and recharges after 30 seconds. |
| Singularity Rounds | 250 CR | Allows projectiles to pierce two additional enemies. |

Purchased perks are stored in an inventory. Players can select one perk to activate for their next Arcade run. The selected perk is consumed when the run begins.

The Perk Shop is exclusive to Arcade Mode.


## Requirements

- **Python:** 3.12 was used during development. The repository does not require a separately installed Python framework.
- **Python built-in Libraries:** Including the random module, math module, enum, etc.
- **Third-party package:** `pygame-ce==2.5.8`, which is imported in the code as `pygame`.
- **Project files:** keep the Python modules and `assets/` directory together.

The complete list of external Python packages needed to run the game is in [`requirements.txt`](requirements.txt).

## How to Run

1. Install Python (3.12 is the development version).
2. Clone or download this repository.
3. Open a terminal in the `System-Failure` project directory.
4. Install the required Python dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the game:

   ```bash
   python main.py
   ```

## Technologies Used

- **Python** — game logic, object-oriented classes, file handling, and story states.
- **Pygame Community Edition (pygame-ce)** — graphics, animation, movement, collision detection, inputs, and audio.
- **Python standard library** — state management, file handling, randomisation, and persistence.

## Credits

Development:
1. Aryan Arora
2. Aarush Sahai

Assets and Sound Effects:

Kenney (graphics and audio): https://kenney.nl/
MichaelAtOz (warning sound): https://freesound.org/people/MichaelAtOz/sounds/427961/

