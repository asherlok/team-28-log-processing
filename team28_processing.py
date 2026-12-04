#Importing the required libraries
import csv
from pathlib import Path
import matplotlib.pyplot as plt

#Input and output files
project_folder=Path(__file__).resolve().parent
csv_file=project_folder/"CubeGUI_2026-12-04_00-08-54.csv"
plot_file=project_folder/"bench_test.png"

#Read the CubeGUI log
with csv_file.open(encoding="utf-8-sig",newline="") as file:
    reader=csv.DictReader(file)
    rows=list(reader)

if len(rows)<2:
    raise ValueError("The log needs at least two rows.")

yaw_column="ATT_YAW" if "ATT_YAW" in rows[0] else "YAW_DEG"

#Extracting the signals and setting the start of the test to be t=0s
start_time_ms=float(rows[0]["cube_time_ms"])

time=[]
pitch=[]
yaw=[]
elevator_pwm=[]
rudder_pwm=[]

for row in rows:
    elapsed_time=(float(row["cube_time_ms"])-start_time_ms)/1000
    time.append(elapsed_time)

    pitch.append(float(row["pitch_deg"]))
    yaw.append(float(row[yaw_column] or "nan"))
    elevator_pwm.append(float(row["elevator_out_us"] or "nan"))
    rudder_pwm.append(float(row["rudder_out_us"] or "nan"))

#Calculate the average logging rate from the Cube timestamps
time_gaps=[]

for i in range(1,len(time)):
    time_gaps.append(time[i]-time[i-1])

duration=time[-1]

if duration<=0 or min(time_gaps)<0:
    raise ValueError("The Cube timestamps must be in chronological order.")

average_rate=(len(time)-1)/duration
largest_gap_ms=max(time_gaps)*1000

print(f"Number of rows: {len(time)}")
print(f"Test duration: {duration:.2f} s")
print(f"Average logging rate: {average_rate:.1f} rows/s")
print(f"Largest gap between rows: {largest_gap_ms:.0f} ms")
print(f"Yaw column: {yaw_column}")

#Plotting pitch/yaw and servo outputs against time
fig,axes=plt.subplots(4,1,sharex=True,figsize=(10,8))
fig.suptitle("Team 28 Empennage Test")

axes[0].axhline(0,color="black",linestyle=":",linewidth=1)
axes[0].plot(time,pitch)
axes[0].set_ylabel("Pitch (deg)")

axes[1].plot(time,yaw)
axes[1].set_ylabel("Yaw (deg)")

axes[2].plot(time,elevator_pwm,color="green")
axes[2].set_ylabel("Elevator PWM (µs)")

axes[3].plot(time,rudder_pwm,color="hotpink")
axes[3].set_ylabel("Rudder PWM (µs)")
axes[3].set_xlabel("Elapsed time (s)")

#Same time axis for all graphs
axes[0].set_xticks(range(0,int(duration)+1,10))
axes[0].set_xlim(0,duration)

for axis in axes:
    axis.tick_params(axis="x",labelbottom=True)
    axis.grid(alpha=0.3)

fig.tight_layout()
fig.savefig(plot_file,dpi=200)
print(f"Plot saved as {plot_file.name}")
plt.show()