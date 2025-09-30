# Log Tail Application - Deployment Guide

## Package Contents

This zip file contains a complete real-time log monitoring web application with the following structure:

```
log_tail_application.zip
├── server/                        # Main application server
│   ├── app.py                     # Flask application entry point
│   ├── requirements.txt           # Python dependencies
│   ├── README.md                  # Detailed documentation
│   ├── index.html                 # Web interface
│   └── src/                       # Modular source code
│       ├── config/
│       │   └── settings.py        # Configuration (Singleton Pattern)
│       ├── models/
│       │   └── messages.py        # Data Transfer Objects
│       ├── strategies/
│       │   └── file_readers.py    # File reading strategies (Strategy Pattern)
│       ├── observers/
│       │   └── websocket_observers.py # WebSocket observers (Observer Pattern)
│       ├── services/
│       │   ├── log_tail_service.py    # Business logic service
│       │   └── factory.py             # Service factory (Factory Pattern)
│       └── utils/
│           └── logger.py          # Logging utility
├── append_timestamp.py            # Log generator for testing
└── output.txt                     # Sample log file

```

## Quick Start

1. **Extract the zip file** to your desired location
2. **Navigate to the server directory**:
   ```bash
   cd server
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Start the log generator** (in separate terminal):
   ```bash
   python ../append_timestamp.py
   ```
5. **Start the server**:
   ```bash
   python app.py
   ```
6. **Open browser** to: http://localhost:5000/log

## Features

- ✅ **Real-time log monitoring** with WebSocket updates
- ✅ **Shows last 50 lines** on initial connection
- ✅ **Thread-safe** multi-client support
- ✅ **Handles file rotation** and truncation
- ✅ **Race condition handling** for concurrent access
- ✅ **Clean architecture** with design patterns
- ✅ **SOLID principles** implementation
- ✅ **Modular code structure** for maintainability

## Design Patterns Used

1. **Singleton Pattern**: Configuration management
2. **Strategy Pattern**: Different file reading strategies
3. **Observer Pattern**: WebSocket client notifications
4. **Factory Pattern**: Service creation
5. **Facade Pattern**: Simplified service interface

## Configuration

Edit `server/src/config/settings.py` to modify:
- Log file path
- Maximum lines to display (default: 50)
- Polling interval (default: 0.5s)
- Server host and port

## Requirements

- Python 3.7+
- Flask 2.3.3
- flask-sock 0.6.0

## Architecture

The application follows clean architecture principles with:
- **Separation of concerns** across modules
- **Dependency injection** via factory pattern
- **Thread safety** with proper locking mechanisms
- **Error handling** and graceful degradation
- **Extensible design** for future enhancements

## Production Deployment

For production use:
1. Use a WSGI server like Gunicorn
2. Configure proper logging
3. Set up reverse proxy (nginx)
4. Use environment variables for configuration
5. Monitor file system events instead of polling

## Support

For issues or questions, refer to the README.md in the server directory for detailed documentation.