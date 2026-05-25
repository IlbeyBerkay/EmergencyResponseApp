# EmergencyResponseApp

EmergencyResponseApp is a hybrid project with a Flask backend and a React Native mobile frontend.
The backend serves the API, the admin/tracker pages, and sends emergency alert emails. The mobile app supports user registration, login, and emergency triggering.

## ✅ What the App Does
- Registers users with emergency contacts
- Authenticates users via JWT
- Triggers emergencies with GPS location
- Stores emergencies in SQLite `emergency.db`
- Sends email alerts to emergency contacts
- Emits live Socket.IO updates for new emergencies
- Serves static admin and tracker pages at `/admin` and `/tracker`

## 📦 Prerequisites
- Python 3.x
- Node.js 22.x or newer
- npm
- Xcode and iOS simulator tools installed

## 🔧 Setup
### Backend
```bash
cd /Users/hiradkhademian/Desktop/My-Portfolio/EmergencyResponseApp
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Mobile frontend
```bash
cd /Users/hiradkhademian/Desktop/My-Portfolio/EmergencyResponseApp/mobil
npm install
npx pod-install ios
```

## 🚀 Run the App
You need three terminals open.

### Terminal 1: Start the Flask backend
```bash
cd /Users/hiradkhademian/Desktop/My-Portfolio/EmergencyResponseApp
source venv/bin/activate
python app.py
```

The backend will listen on `http://0.0.0.0:5001`.

### Terminal 2: Start Metro
```bash
cd /Users/hiradkhademian/Desktop/My-Portfolio/EmergencyResponseApp/mobil
npx react-native start --port 8081
```

### Terminal 3: Run the iOS simulator
```bash
cd /Users/hiradkhademian/Desktop/My-Portfolio/EmergencyResponseApp/mobil
npx react-native run-ios --simulator="iPhone 16"
```

## 📱 Real Device Testing
For a real iPhone, run:
```bash
cd /Users/hiradkhademian/Desktop/My-Portfolio/EmergencyResponseApp/mobil
npx react-native run-ios --device="Your iPhone Name"
```

Then update `mobil/src/services/api.ts`:
```ts
const REAL_DEVICE_BACKEND = 'http://192.168.x.x:5001';
const USE_REAL_DEVICE = true;
```
Replace `192.168.x.x` with your Mac's local LAN IP.

> For simulator testing, keep `USE_REAL_DEVICE` set to `false`.

## 📍 Backend Host Configuration
The mobile app uses `mobil/src/services/api.ts` to choose the API host:
- simulator: `http://127.0.0.1:5001`
- real device: `http://<your-mac-ip>:5001`

## ✅ App Flow
1. Register a user and emergency contacts.
2. Log in to the app.
3. Trigger an emergency from the mobile app.
4. The backend saves the event, sends alerts, and broadcasts a Socket.IO event.
5. The app can open the admin page automatically after emergency trigger.

## 🧪 Verification
- Backend terminal shows Flask running
- Metro terminal shows Metro listening on `localhost:8081`
- iOS terminal shows successful launch
- Simulator loads the mobile UI

## 🛑 Stop the app
Close all open terminals or press `Ctrl+C` in each.

## 🔄 Code changes
- Backend code: restart only the Flask terminal
- React Native JS/TS code: hot reload usually updates automatically
- Native or iOS package changes: rerun `npx react-native run-ios --simulator="iPhone 16"`
