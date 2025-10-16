# Weather Station Data Collector

Collects weather data from a Meteobridge personal weather station and stores it in InfluxDB at regular intervals.

## Features

- 🌤️ Fetches real-time weather data from Meteobridge
- 📊 Stores data in InfluxDB time-series database
- ⏱️ Configurable collection interval
- 🔧 Environment-based configuration
- 📝 Comprehensive logging
- 🛡️ Graceful shutdown handling

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## Configuration

Edit the `.env` file with your settings:

- **Meteobridge**: IP address, credentials, timezone
- **InfluxDB**: URL, token, organization, bucket
- **Collection**: Interval in seconds (default: 10)

## Usage

Run the collector:
```bash
python main.py
```

The collector will:
1. Run an initial data collection immediately
2. Schedule periodic collections based on `COLLECTION_INTERVAL`
3. Continue running until stopped with Ctrl+C

## Running as a Service

### systemd (Linux)

Create `/etc/systemd/system/weather-collector.service`:

```ini
[Unit]
Description=Weather Station Data Collector
After=network.target influxdb.service

[Service]
Type=simple
User=your-user
WorkingDirectory=/path/to/weather_collector
Environment="PATH=/path/to/weather_collector/venv/bin"
ExecStart=/path/to/weather_collector/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable weather-collector
sudo systemctl start weather-collector
sudo systemctl status weather-collector
```

## Project Structure

```
weather_collector/
├── config/          # Configuration management
├── services/        # External service clients
├── models/          # Data models
├── utils/           # Utilities (logging, etc.)
└── main.py          # Application entry point
```

## Logging

Logs are written to stdout with configurable levels (DEBUG, INFO, WARNING, ERROR).
Set `LOG_LEVEL` in `.env` to control verbosity.

## License

MIT