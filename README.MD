# Python Chess App ♟️

A desktop chess application built in Python that mimics the look and feel of chess.com.  
The game supports both **pass-and-play** mode and a **vs-AI** mode with legal move validation and interactive UI.

## ✨ Features

- ♟️ Full chess rules and legal move validation  
- 👥 Pass-and-play mode (2 players on the same device)  
- 🤖 Vs-AI mode  
- 🖱 Click-to-move interface  
- 🟢 Highlighted legal moves  
- 🎨 Chess.com-style board colors  
- 📦 Clean project structure  
- ⚡ Fast and lightweight desktop app

## 🛠 Tech Stack

- **Language:** Python 3  
- **Game Engine / UI:** Pygame  
- **Chess Logic:** python-chess  
- **AI:** Basic move-selection AI (upgradable to Minimax)  

## 📦 Installation

Follow these steps to run the project locally.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/MHK2002/python-chess-app.git
cd python-chess-app
```
### 2️⃣ Create and Activate Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
(On Windows: venv\Scripts\activate)
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Game
```bash
python main.py
```
### 🎮 Game Modes
👥 Pass-and-Play Mode
Two players take turns on the same computer.

🤖 Vs-AI Mode
Play against a basic AI opponent that selects legal moves automatically.

### ♟ Controls
Click on a piece to select it

Legal moves are highlighted

Click on a highlighted square to move

Game automatically switches turns

### 🚀 Future Improvements
Minimax AI with difficulty levels

Drag-and-drop movement

Move animations

Sound effects

Menu screen (PVP / VS-AI)

Check and checkmate indicators

Pawn promotion UI

Game history and undo

### 📸 Screenshots
![alt text](<Screenshot 1.png>) ![alt text](<Screenshot 2.png>) ![alt text](<Screenshot 3.png>)

### 📄 License
This project is open-source and available under the MIT License.