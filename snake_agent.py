# snake_agent.py
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
from collections import deque
import random
import os

class LinearQNet(nn.Module):
    """Neural Network for Q-Learning"""
    def __init__(self, input_size, hidden_size, output_size):
        super().__init__()
        self.linear1 = nn.Linear(input_size, hidden_size)
        self.linear2 = nn.Linear(hidden_size, hidden_size)
        self.linear3 = nn.Linear(hidden_size, output_size)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(0.1)
    
    def forward(self, x):
        x = self.relu(self.linear1(x))
        x = self.dropout(x)
        x = self.relu(self.linear2(x))
        x = self.dropout(x)
        x = self.linear3(x)
        return x

class QTrainer:
    """Trainer for the Q-Network"""
    def __init__(self, model, lr=0.001, gamma=0.9):
        self.model = model
        self.lr = lr
        self.gamma = gamma
        self.optimizer = optim.Adam(model.parameters(), lr=self.lr)
        self.criterion = nn.MSELoss()
    
    def train_step(self, state, action, reward, next_state, done):
        state = torch.tensor(np.array(state), dtype=torch.float)
        next_state = torch.tensor(np.array(next_state), dtype=torch.float)
        action = torch.tensor(np.array(action), dtype=torch.long)
        reward = torch.tensor(np.array(reward), dtype=torch.float)
        done = torch.tensor(np.array(done), dtype=torch.bool)

        if state.dim() == 1:
            state = state.unsqueeze(0)
            next_state = next_state.unsqueeze(0)
            action = action.unsqueeze(0)
            reward = reward.unsqueeze(0)
            done = done.unsqueeze(0)

        pred = self.model(state)
        target = pred.clone().detach()

        with torch.no_grad():
            next_pred = self.model(next_state)
            q_next = torch.max(next_pred, dim=1).values
            q_new = reward + self.gamma * q_next * (~done)

        target[torch.arange(len(action)), action] = q_new

        self.optimizer.zero_grad()
        loss = self.criterion(pred, target)
        loss.backward()
        self.optimizer.step()
        return loss.item()

class SnakeAgent:
    """Reinforcement Learning Agent"""
    def __init__(self, input_size=11, hidden_size=256, output_size=3, 
                 lr=0.001, gamma=0.9, epsilon=0.8, epsilon_decay=0.995, 
                 min_epsilon=0.01, memory_size=100000):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        self.lr = lr
        self.gamma = gamma
        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.min_epsilon = min_epsilon
        self.memory_size = memory_size
        
        # Replay memory (experience replay)
        self.memory = deque(maxlen=self.memory_size)
        
        # Q-Network and Trainer
        self.model = LinearQNet(input_size, hidden_size, output_size)
        self.trainer = QTrainer(self.model, lr=lr, gamma=gamma)
        
        # Metrics
        self.total_games = 0
        self.total_score = 0
        self.scores = []
        self.avg_scores = []
        self.high_score = 0
    
    def get_action(self, state):
        """
        Choose action using epsilon-greedy policy
        0: straight, 1: right, 2: left
        """
        # Exploration
        if random.random() < self.epsilon:
            return random.randint(0, self.output_size - 1)
        
        # Exploitation
        state_tensor = torch.tensor(state, dtype=torch.float).unsqueeze(0)
        with torch.no_grad():
            q_values = self.model(state_tensor)
        return torch.argmax(q_values).item()
    
    def remember(self, state, action, reward, next_state, done):
        """Store experience in replay memory"""
        self.memory.append((state, action, reward, next_state, done))
    
    def train_long_memory(self, batch_size=1000):
        """Train on a single batched forward/backward pass from replay memory"""
        if len(self.memory) < batch_size:
            batch_size = len(self.memory)
        batch = random.sample(self.memory, batch_size)
        states, actions, rewards, next_states, dones = zip(*batch)
        self.trainer.train_step(states, actions, rewards, next_states, dones)
    
    def train_short_memory(self, state, action, reward, next_state, done):
        """Train on immediate experience"""
        self.trainer.train_step(state, action, reward, next_state, done)
    
    def update_epsilon(self):
        """Decay epsilon for less exploration over time"""
        self.epsilon = max(self.min_epsilon, self.epsilon * self.epsilon_decay)
    
    def save_model(self, filename='snake_model.pth'):
        """Save the trained model"""
        torch.save(self.model.state_dict(), filename)
        print(f"Model saved to {filename}")
    
    def load_model(self, filename='snake_model.pth'):
        """Load a trained model"""
        if os.path.exists(filename):
            self.model.load_state_dict(torch.load(filename))
            print(f"Model loaded from {filename}")
            return True
        else:
            print(f"Model file {filename} not found")
            return False