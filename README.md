# AVDASI 2 Team 28 Empennage Log Processing

Takes a .csv from a test in CubeGUI and creates graphs of pitch, yaw, elevator PWM, rudder PWM against time. 

## Setup and Use (Windows)
1. Clone the repository
    ```powershell
    git clone https://github.com/asherlok/team-28-log-processing.git
    cd team-28-log-processing
    ```
2. Create a virtual environment in the terminal and install Matplotlib

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
3. Put the .csv from CubeGUI's "Logs" folder into the same folder as "team28_processing.py". Then match the filename at the top of the script
4. Run the script
   ```powershell
   .\.venv\Scripts\python.exe team28_processing.py
   ```

## Setup and Use (macOS)
1. Clone the repository:

   ```bash
   git clone https://github.com/asherlok/team-28-log-processing.git
   cd team-28-log-processing
   ```
2. Create a virtual environment and install Matplotlib:

   ```bash
   python3 -m venv .venv
   ./.venv/bin/python -m pip install -r requirements.txt
   ```
3. Put the CSV from CubeGUI's `Logs` folder next to `team28_processing.py`. Update the filename at the top of the script to match your CSV.
4. Run the script:

   ```bash
   ./.venv/bin/python team28_processing.py
   ```