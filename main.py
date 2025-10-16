"""
Weather Station Data Collector
Collects data from Meteobridge and stores in InfluxDB at regular intervals
"""

import signal
import sys
import time
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.interval import IntervalTrigger

from config import settings
from services import MeteobridgeClient, InfluxDBService
from utils import setup_logger


logger = setup_logger('main')
scheduler = BlockingScheduler()


def collect_and_store_data():
    """Main data collection function"""
    try:
        logger.info("Starting data collection cycle...")
        
        # Initialize services
        meteobridge = MeteobridgeClient()
        influxdb = InfluxDBService()
        
        # Fetch data from Meteobridge
        reading = meteobridge.fetch_data()
        logger.info(f"Fetched {len(reading.readings)} sensor readings")
        
        # Write to InfluxDB
        success = influxdb.write_reading(reading)
        
        if success:
            logger.info("Data collection cycle completed successfully")
        else:
            logger.warning("Data collection completed with errors")
            
    except Exception as e:
        logger.error(f"Error in data collection cycle: {e}", exc_info=True)


def signal_handler(signum, frame):
    """Handle shutdown signals gracefully"""
    logger.info(f"Received signal {signum}. Shutting down gracefully...")
    scheduler.shutdown(wait=False)
    sys.exit(0)


def main():
    """Main entry point"""
    logger.info("=" * 60)
    logger.info("Weather Station Data Collector")
    logger.info("=" * 60)
    logger.info(f"Configuration: {settings}")
    logger.info(f"Collection interval: {settings.COLLECTION_INTERVAL} seconds")
    logger.info(f"Station: {settings.METEOBRIDGE_STATION_TAG}")
    logger.info(f"InfluxDB: {settings.INFLUXDB_URL}")
    logger.info("=" * 60)
    
    # Register signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Run once immediately
    logger.info("Running initial data collection...")
    collect_and_store_data()
    
    # Schedule periodic collection
    scheduler.add_job(
        collect_and_store_data,
        trigger=IntervalTrigger(seconds=settings.COLLECTION_INTERVAL),
        id='collect_weather_data',
        name='Collect weather data from Meteobridge',
        replace_existing=True
    )
    
    logger.info("Scheduler started. Press Ctrl+C to stop.")
    
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler stopped.")


if __name__ == "__main__":
    main()