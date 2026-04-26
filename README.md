# 🎙️ Python Voice Assistant

A functional, hands-free voice assistant built with Python. This assistant uses speech recognition and text-to-speech technology to automate common web tasks, control system applications, and perform smart searches.

---

## 🚀 Features

- **Voice Recognition**  
  Uses Google Speech Recognition API to understand user commands.

- **Web Automation**  
  Instantly opens platforms like Gmail, YouTube, Spotify, Outlook, and Google Calendar.

- **Media Control**  
  Searches for and plays songs or videos directly on YouTube.

- **Smart Search**  
  Performs Google searches automatically if a specific command isn't recognized.

- **System Utilities**  
  Quick access to local tools like the Windows Calculator.

- **Conversational Logic**  
  Handles basic greetings and conversational phrases for a more natural interaction.

---

## 🛠️ Technologies Used

- Python 3.x  
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) — Convert voice to text  
- [pyttsx3](https://pypi.org/project/pyttsx3/) — Offline text-to-speech  
- `webbrowser` & `os` — System and browser automation  

---

## 📋 Prerequisites

Install the required libraries before running the assistant:

```bash
pip install speechrecognition
pip install pyttsx3
pip install pyaudio
```bash
pip install -r requirements.txt

⚠️ If you face issues installing pyaudio, try:

pip install pipwin
pipwin install pyaudio
⚙️ How to Run
Clone the repository
git clone https://github.com/your-username/voice-assistant.git
Navigate to the project directory
cd voice-assistant
Run the application
python app.py
🗣️ Example Commands
Command	Action
Open Gmail	Opens Gmail in your default browser
Play Song Name	Plays the song on YouTube
Open Calculator	Launches the Windows Calculator
Search for Topic	Performs a Google search
Stop / Bye	Exits the assistant
🤝 Contributing

Contributions, issues, and feature requests are welcome!
Feel free to check the issues page and submit a pull request.

📌 Notes
Make sure your microphone is properly configured.
Internet connection is required for speech recognition.