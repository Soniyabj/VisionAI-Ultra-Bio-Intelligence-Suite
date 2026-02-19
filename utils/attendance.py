import pandas as pd
from datetime import datetime
import os
import logging

logger = logging.getLogger(__name__)

def mark_attendance(name, filename="attendance.csv"):
    """
    Marks attendance in a CSV file. Prevents duplicate entry for the same person on the same day.
    """
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")

    # Ensure file exists
    if not os.path.isfile(filename):
        df = pd.DataFrame(columns=["Name", "Date", "Time"])
        df.to_csv(filename, index=False)
        logger.info(f"Created new attendance file: {filename}")

    try:
        df = pd.read_csv(filename)
        
        # Check if already present today
        already_present = df[(df['Name'] == name) & (df['Date'] == date_str)]
        
        if already_present.empty:
            new_record = pd.DataFrame([[name, date_str, time_str]], columns=["Name", "Date", "Time"])
            df = pd.concat([df, new_record], ignore_index=True)
            df.to_csv(filename, index=False)
            logger.info(f"Attendance marked for {name} at {time_str}")
            return True
        else:
            logger.info(f"{name} already marked for today.")
            return False
            
    except Exception as e:
        logger.error(f"Error marking attendance for {name}: {e}")
        return False

if __name__ == "__main__":
    # Test marking
    mark_attendance("Test User")
