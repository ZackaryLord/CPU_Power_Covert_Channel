CPS 463 – Power Covert Channel Central Michigan University 

Author: Zackary Lord 

System: Apple M1 MacBook Pro 8GB RAM

Tool: macOS powermetrics

# Project Overview
This project uses CPU power usage to send a message between two programs. 
The sender changes CPU activity to send 1s and 0s, and the receiver uses the power measurements to read the message.
The message used was 0101101001001100, which spells ZL.

	•	1 = High CPU activity
	•	0 = Low CPU activity
	•	Threshold = 2.405 W

Files:

	•	sender.py – Sends the message.
	•	receiver.py – Reads the power measurements and decodes the message.
	•	calibration_test.py and calibration_test_2.py – Used for the calibration tests.
	•	calibrate.py – Finds the power threshold.
	•	parse_trace.py – Gets the power values from the measurement files.
	•	plot_trace.py – Makes the power trace graphs.
	•	plot_fig3HeatMap.py – Makes the heat map for the quiet and noisy runs.


# Setup and Calibration
Python 3 is needed. Matplotlib and NumPy are used for the graphs.
Install them with: 

	•	python3 -m pip install matplotlib numpy
I first collected measurements with the computer idle and then while the CPU was busy. To start collecting measurements:

	•	sudo powermetrics --samplers cpu_power -i 1000 -o cal_trace.txt

While that was running, I ran one of the calibration scripts in another terminal. After the test finished, I stopped the measurement and ran:

	•	python3 calibrate.py
	•	Gives the threshold of 2.405W



# Running the Experiments
For each run, I started powermetrics first and then ran sender.py in another terminal. Once the message was sent, I stopped the measurement.

	•	sudo powermetrics --samplers cpu_power -i 1000 -o exp1_trace.txt
	

# Experiment 1 – Baseline
This was the normal run without extra background activity. I used 3 seconds per bit.

	•	In sender.py: bit_time = 3
	•	In receiver.py: watts = get_watts("exp1_trace.txt") spb = 3
	•	These were the raw baseline measurements used for the project
						
# Experiment 2 – Different Speeds
For this experiment, I changed the bit time to see how well the message would come through at different speeds.
1 second per bit:

	•	sender.py: bit_time = 1
	•	receiver.py: watts = get_watts("exp2_1s_trace.txt") spb = 1

5 seconds per bit:

	•	sender.py: bit_time = 5
	•	receiver.py: watts = get_watts("exp1_5s_trace.txt") spb = 5

I also did extra attempts at 1 second per bit. Each attempt had its own trace file, so I changed the filename in receiver.py depending on which run I was checking.


# Experiment 3 – Noise
For this run, I went back to 3 seconds per bit and played four 4K YouTube videos at the same time.

	•	sender.py: bit_time = 3
	•	receiver.py: watts = get_watts("exp3_noise_trace.txt") spb = 3

Decoding and Figures
After each run, I used:

	•	python3 receiver.py

The receiver tries different starting positions to find where the message begins. It then prints the decoded message and BER, which tells me how many bits were wrong.


# Plot Figures

	•	python3 plot_trace.py
	•	python3 plot_fig3HeatMap.py

plot_trace.py makes the power graphs for the runs. plot_fig3HeatMap.py compares the quiet run with the noisy run.


# Data Files
These are the raw measurement files used for the project:

	•	cal_trace.txt
	•	exp1_trace.txt
	•	exp2_1s_trace.txt
	•	exp2_1s_trace_3.txt
	•	exp2_1s_trace_4.txt
	•	exp1_5s_trace.txt
	•	exp3_noise_trace.txt
# PDF Report
Download it, there seemed to be an issue with github where you cannot preview the PDF file inside of the application. 

