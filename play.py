import pygame
from snake_game import SnakeGame
from snake_agent import SnakeAgent
import os
import glob

MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models')

def play():
    game = SnakeGame()
    agent = SnakeAgent(hidden_size=128)

    models_to_try = [
        os.path.join(MODEL_DIR, 'snake_model_fast.pth'),
        os.path.join(MODEL_DIR, 'snake_model_final.pth'),
    ]

    checkpoint_files = sorted(glob.glob(os.path.join(MODEL_DIR, 'snake_model_fast_ep*.pth')))
    models_to_try.extend(checkpoint_files[-3:])
    
    model_loaded = False
    for model_file in models_to_try:
        if os.path.exists(model_file):
            if agent.load_model(model_file):
                print(f"✅ Loaded model: {model_file}")
                model_loaded = True
                break
    
    if not model_loaded:
        print("❌ No model found! Please train first:")
        print("   Run: python train.py")
        return
    
    # No exploration during play
    agent.epsilon = 0
    
    print("\n" + "="*60)
    print("🐍 WATCHING TRAINED SNAKE PLAY")
    print("="*60)
    print("The snake will play using its trained brain")
    print("Press ESC or close the window to quit")
    print("="*60)
    
    games_to_play = 5
    total_score = 0
    
    for game_num in range(games_to_play):
        state = game.reset()
        done = False
        score = 0
        
        while not done:
            # Check for quit events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        return
            
            # Get action from trained agent
            action_idx = agent.get_action(state)
            action = [0, 0, 0]
            action[action_idx] = 1
            
            # Play step
            state, _, done, score = game.play_step(action)
            
            # Delay for viewing
            pygame.time.delay(50)
        
        print(f"Game {game_num + 1}: Score = {score}")
        total_score += score
        
        pygame.time.delay(1000)
    
    # Summary
    print("\n" + "="*60)
    print("GAME SUMMARY")
    print("="*60)
    print(f"Games Played: {games_to_play}")
    print(f"Average Score: {total_score / games_to_play:.2f}")
    print(f"Total Score: {total_score}")
    print("="*60)
    
    pygame.quit()

if __name__ == "__main__":
    play()