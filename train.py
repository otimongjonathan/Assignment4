import numpy as np
import random
import time
import matplotlib.pyplot as plt
from snake_agent import SnakeAgent


class FastSnakeGame:
    """Headless snake game for fast training (no rendering)"""

    def __init__(self, width=640, height=480, block_size=20):
        self.width = width
        self.height = height
        self.block_size = block_size
        self.reset()

    def reset(self):
        self.direction = 0  # 0=Right, 1=Down, 2=Left, 3=Up
        cx = (self.width // 2 // self.block_size) * self.block_size
        cy = (self.height // 2 // self.block_size) * self.block_size
        self.snake = [
            [cx, cy],
            [cx - self.block_size, cy],
            [cx - 2 * self.block_size, cy],
        ]
        self.score = 0
        self.frame_iteration = 0
        self._place_food()
        return self._get_state()

    def _place_food(self):
        """Place food randomly"""
        max_x = (self.width - self.block_size) // self.block_size
        max_y = (self.height - self.block_size) // self.block_size
        while True:
            x = random.randint(0, max_x) * self.block_size
            y = random.randint(0, max_y) * self.block_size
            self.food = [x, y]
            if self.food not in self.snake:
                break

    def play_step(self, action):
        """Take a step in the game"""
        self.frame_iteration += 1

        self._move(action)  # update direction first
        head = self.snake[0]

        if self.direction == 0:
            new_head = [head[0] + self.block_size, head[1]]
        elif self.direction == 1:
            new_head = [head[0], head[1] + self.block_size]
        elif self.direction == 2:
            new_head = [head[0] - self.block_size, head[1]]
        else:
            new_head = [head[0], head[1] - self.block_size]

        self.snake.insert(0, new_head)

        reward = 0
        done = False

        if self.snake[0] == self.food:
            self.score += 1
            reward = 10
            self._place_food()
        else:
            self.snake.pop()

        if self._is_collision():
            done = True
            reward = -10

        if not done and self.frame_iteration > 100 * len(self.snake):
            done = True
            reward = -10

        return self._get_state(), reward, done, self.score

    def _move(self, action):
        """Update direction based on action [straight, right, left]"""
        if np.array_equal(action, [0, 1, 0]):
            self.direction = (self.direction + 1) % 4
        elif np.array_equal(action, [0, 0, 1]):
            self.direction = (self.direction - 1) % 4

    def _is_collision(self, pt=None):
        if pt is None:
            pt = self.snake[0]
        if pt[0] >= self.width or pt[0] < 0 or pt[1] >= self.height or pt[1] < 0:
            return True
        if pt in self.snake[1:]:
            return True
        return False

    def _get_state(self):
        head = self.snake[0]
        point_left = [head[0] - self.block_size, head[1]]
        point_right = [head[0] + self.block_size, head[1]]
        point_up = [head[0], head[1] - self.block_size]
        point_down = [head[0], head[1] + self.block_size]

        dir_left = self.direction == 2
        dir_right = self.direction == 0
        dir_up = self.direction == 3
        dir_down = self.direction == 1

        state = [
            (dir_right and self._is_collision(point_right)) or
            (dir_left and self._is_collision(point_left)) or
            (dir_up and self._is_collision(point_up)) or
            (dir_down and self._is_collision(point_down)),

            (dir_up and self._is_collision(point_right)) or
            (dir_down and self._is_collision(point_left)) or
            (dir_left and self._is_collision(point_up)) or
            (dir_right and self._is_collision(point_down)),

            (dir_down and self._is_collision(point_right)) or
            (dir_up and self._is_collision(point_left)) or
            (dir_right and self._is_collision(point_up)) or
            (dir_left and self._is_collision(point_down)),

            dir_left, dir_right, dir_up, dir_down,

            self.food[0] < head[0],
            self.food[0] > head[0],
            self.food[1] < head[1],
            self.food[1] > head[1],
        ]

        return np.array(state, dtype=int)


def train_fast():
    """Fast training without rendering"""
    game = FastSnakeGame()
    agent = SnakeAgent(
        input_size=11,
        hidden_size=128,
        output_size=3,
        lr=0.001,
        gamma=0.9,
        epsilon=1.0,
        epsilon_decay=0.997,
        min_epsilon=0.01,
        memory_size=100000,
    )

    num_episodes = 3000
    batch_size = 256
    target_score = 30

    print("=" * 60)
    print("FAST TRAINING - NO GRAPHICS")
    print("=" * 60)
    print(f"Training for {num_episodes} episodes...")
    print("=" * 60)

    import os, glob, json
    MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models')
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Resume from checkpoint if available
    checkpoints = sorted(glob.glob(os.path.join(MODEL_DIR, 'snake_model_fast_ep*.pth')))
    if checkpoints:
        last = checkpoints[-1]
        agent.load_model(last)
        meta_file = last.replace('.pth', '_meta.json')
        if os.path.exists(meta_file):
            with open(meta_file) as f:
                meta = json.load(f)
            agent.epsilon = meta['epsilon']
            print(f"Resuming from {last}, epsilon={agent.epsilon:.3f}")
        else:
            agent.epsilon = agent.min_epsilon
            print(f"Resuming from {last}, no meta found, epsilon={agent.epsilon:.3f}")

    scores = []
    high_score = 0
    avg_scores = []
    start_time = time.time()

    for episode in range(num_episodes):
        state = game.reset()
        done = False
        score = 0

        while not done:
            action_idx = agent.get_action(state)
            action = [0, 0, 0]
            action[action_idx] = 1

            next_state, reward, done, score = game.play_step(action)

            agent.train_short_memory(state, action_idx, reward, next_state, done)
            agent.remember(state, action_idx, reward, next_state, done)

            state = next_state

        # Replay once per episode, not every step
        if len(agent.memory) >= batch_size:
            agent.train_long_memory(batch_size)

        scores.append(score)
        agent.update_epsilon()

        if score > high_score:
            high_score = score

        avg_score = np.mean(scores[-100:]) if len(scores) >= 100 else np.mean(scores)
        avg_scores.append(avg_score)

        if (episode + 1) % 10 == 0:
            elapsed = time.time() - start_time
            speed = (episode + 1) / elapsed
            print(
                f"Episode {episode+1}/{num_episodes} | "
                f"Score: {score} | "
                f"Avg: {avg_score:.1f} | "
                f"High: {high_score} | "
                f"Epsilon: {agent.epsilon:.3f} | "
                f"Speed: {speed:.1f} ep/s"
            )

        if (episode + 1) % 100 == 0:
            ckpt = os.path.join(MODEL_DIR, f"snake_model_fast_ep{episode+1}.pth")
            agent.save_model(ckpt)
            with open(ckpt.replace('.pth', '_meta.json'), 'w') as f:
                json.dump({'epsilon': agent.epsilon, 'episode': episode + 1}, f)

        if high_score >= target_score and episode > 100:
            print(f"\nReached target score {target_score} at episode {episode+1}!")
            break

    agent.save_model(os.path.join(MODEL_DIR, "snake_model_fast.pth"))

    print("\n" + "=" * 60)
    print("TRAINING COMPLETE!")
    print("=" * 60)
    print(f"Games Played:   {len(scores)}")
    print(f"Average Score:  {np.mean(scores):.2f}")
    print(f"Best Score:     {high_score}")
    print(f"Final Epsilon:  {agent.epsilon:.3f}")
    print(f"Total Time:     {(time.time() - start_time)/60:.2f} minutes")
    print("=" * 60)
    print("\nModel saved as 'snake_model_fast.pth'")
    print("Run: python play.py  to watch it play!")

    try:
        plt.figure(figsize=(15, 5))

        plt.subplot(1, 3, 1)
        plt.plot(scores)
        plt.title("Scores")
        plt.xlabel("Episode")
        plt.ylabel("Score")
        plt.grid(True)

        plt.subplot(1, 3, 2)
        plt.plot(avg_scores)
        plt.title("Average Score (100 games)")
        plt.xlabel("Episode")
        plt.ylabel("Avg Score")
        plt.grid(True)

        plt.subplot(1, 3, 3)
        plt.hist(scores[-100:], bins=20, edgecolor="black")
        plt.title("Score Distribution (last 100)")
        plt.xlabel("Score")
        plt.ylabel("Frequency")

        plt.tight_layout()
        plt.savefig("training_results.png")
        print("Results plot saved as 'training_results.png'")
        plt.show()
    except Exception:
        print("Plot saved but couldn't display")

    return agent, scores


if __name__ == "__main__":
    agent, scores = train_fast()
