import serial
import csv
from time import sleep
from datetime import datetime, timedelta
import smtplib
from email.mime.text import MIMEText
import ast
import tkinter as tk
import threading
import os

# Initiative

name=0
rfid=0
tin=0
tout=0
tth=0
mode=0
shift = ''
mode=''
tin=''
tout=''
tth=''

flagnight=''
flagday=''


# Serial port setup
"""try:
    ser = serial.Serial('/dev/ttyUSB0', 9600)
except:
    print("Serial connection not connected")
    sleep(5)
    exit()"""


# Load data from text files

#monthfinder for new run
with open("monthfinder.txt","r") as file:
    a=file.read().strip()
    a=str(a)
filenameday = "attendance_day" + a + ".csv"
filenamenight = "attendance_night" + a + ".csv"


with open("1serial.txt", "r") as file:
    file.seek(0)
    data = file.read()
    serial = ast.literal_eval(data)
    
with open("2RFID.txt", "r") as file:
    file.seek(0)
    data = file.read()
    RFID = ast.literal_eval(data)

with open("3name.txt", "r") as file:
    file.seek(0)
    data = file.read()
    namelist = ast.literal_eval(data)

with open("4email.txt", "r") as file:
    file.seek(0)
    data = file.read()
    emaillist = ast.literal_eval(data)
    
# Declaration 
p = []
timein = []
timeout = []
totalhour = []

#  Variables for tracking attendance 

p = [0] * (len(RFID))
timein = [''] * (len(RFID))
timeout = [''] * (len(RFID))
totalhour = [0] * (len(RFID)+1)


# UI-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-UI#

# Create main window
root = tk.Tk()
root.title("SKI Attendance System")
root.geometry("400x300")
root.configure(bg="#f5f5f5")

# Create frame for attendance details
frame = tk.Frame(root, bg="white", bd=2, relief="ridge", padx=10, pady=10)
frame.pack(pady=20, padx=20, fill="both", expand=True)

# Labels inside the frame
title = tk.Label(frame, text="Attendance Details", font=("Arial", 14, "bold"), bg="white")
title.pack(pady=5)

name_label = tk.Label(frame, text="Name: ", font=("Arial", 12), bg="white")
name_label.pack(anchor="w")

rfid_label = tk.Label(frame, text="RFID: ", font=("Arial", 12), bg="white")
rfid_label.pack(anchor="w")

timein_label = tk.Label(frame, text="Check-In: ", font=("Arial", 12), bg="white")
timein_label.pack(anchor="w")

timeout_label = tk.Label(frame, text="Check-Out: ", font=("Arial", 12), bg="white")
timeout_label.pack(anchor="w")

totalhour_label = tk.Label(frame, text="Total Hours: ", font=("Arial", 12), bg="white")
totalhour_label.pack(anchor="w")

shift_label = tk.Label(frame, text="Shift: ", font=("Arial", 12), bg="white")
shift_label.pack(anchor="w")

# Function to update labels dynamically
def update_labels(name, rfid, timein, timeout, totalhour, shift):
    name_label.config(text=f"Name: {name}")
    rfid_label.config(text=f"RFID: {rfid}")
    timein_label.config(text=f"Time In: {timein}")
    timeout_label.config(text=f"Time Out: {timeout}")
    totalhour_label.config(text=f"Total Hours: {totalhour}")
    shift_label.config(text=f"Shift: {shift}")
    root.update()


# Auto clear
def clear_terminal():
    os.system('clear' if os.name == 'posix' else 'cls')

# UI-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-UI#

# Temp system

def timecheckin(x):
    with open("temptimein.csv", 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(x)

def timecheckout(y):
    with open("temptimeout.csv", 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(y)
        
def timechecktotal(z):
    with open("temptimetotal.csv", 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(z)
        
# EMAIL_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-EMAIL#
# Email parameter setup

def setemailpara(toemail, tokennum, name, timein, flag3, session):

    manager = "vijayanth998@gmail.com"
    manager_name = "Vijayanth"

    #recipient_email, tokennum, name, timein

    token=[name,tokennum]
    time= int(timein)

    #time=timein
    if(session == "day"):
        if(time>=18 and time<= 21):
            checked ="out"
            oppochecked ="in"
        elif(time>=7 and time<=10):
            checked ="in"
            oppochecked="out"
        else:
            checked ="in/out"
            oppochecked="in/out"
    else:
        if(time>=7 and time<= 10):
            checked ="out"
            oppochecked ="in"
        elif(time>=18 and time<=21):
            checked ="in"
            oppochecked="out"
        else:
            checked ="in/out"
            oppochecked="in/out"
        
    time=str(time)
    if(flag3==1):
        body="Hello "+manager_name+", we  noticed that "+ token[0]+","+token[1]+" had checked "+checked+" at "+time+":00 but did not  check "+oppochecked+" from the office for "+session+" shift. This has been informed to "+token[0]+"."
        to_email=manager
    else:
        body="Hi "+ token[0]+","+token[1]+", we  noticed that your check-"+checked+" was completed at "+time+":00 but your check-"+oppochecked+" was not completed for "+session+" shift. Please remember to check "+oppochecked+" next time.This has been informed to the manager."
        to_email=toemail

    subject = tokennum+"- had not checked "+checked
    #body, subject,to_email
    send_email(to_email, subject, body)

# Sending email

def send_email(to_email, subject, body):
    SMTP_SERVER = 'smtp.gmail.com'
    SMTP_PORT = 587

    EMAIL = 'management.emrdc@gmail.com'
    PASSWORD = 'tsoigddexnaxjjtj'

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = EMAIL
    msg['To'] = to_email
    print(to_email,'\n',subject,'\n',body)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL, PASSWORD)
            server.sendmail(EMAIL, to_email, msg.as_string())
        print(f"Email sent successfully to {to_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")
        
# EMAIL_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-EMAIL#
# Make total Hours_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-#
def maketotal_hours(nightorday,a):
    # File path
    a= str(a)
    nightorday=str(nightorday)
    file_path = "attendance_"+nightorday+a+".csv"

    # Read the CSV data
    rows = []
    with open(file_path, "r") as file:
        reader = csv.reader(file)
        data = list(reader)  # Convert to list for easy processing
    print(data)
    # Extract headers and data separately
    headers = data[0]  # First row (column names)
    data_rows = data[1:]  # Remaining rows (data)

    # Initialize total sum list (starting with 'Total Hours' label)
    total_hours = ["Total Hours"]

    # Iterate over each column (except the first 'Date/Time' column)
    for col_idx in range(1, len(headers)):  
        column_sum = 0
        for row in data_rows:
            try:
                column_sum += float(row[col_idx])  # Convert to float and sum up
            except ValueError:
                pass  # Skip if there's a non-numeric value (like Date/Time)
        print(column_sum)
        column_sum_final = (int(column_sum) // 1 )+ (((column_sum % 1) * 60)/100)
        total_hours.append(column_sum_final)  # Append total to the list
        
    # Append the total hours row to data
    data.append(total_hours)

    # Write back to CSV
    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)

    print("Total working hours added successfully at the last row!")
# Make total Hours_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-#




# Main Loop _-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-##
try:
    while True:
        #if ser.in_waiting > 0:
            sleep(0.2)
            #data = ser.readline().decode('utf-8', errors='ignore').strip() 
            data= input("input data here:")
            try:
                rfid, unwantedflag = data.split(",")
            except:
                print("Reseting,....")
                sleep(2)
                continue
            if (data != ''):
                
                # Getting data
                rfid = str(rfid)

                # Getting current time
                now = datetime.now()
                
                # temp--------__________-------_____-----
                now_hour= float(input("Nowhour :"))
                now_minute = 0.0 #float(input("Nowminute :"))
                # temp--------__________-------_____-----
                
                # Temp __________---------__________---------__________---------
                # Flag Declaration
                flag = '1' if ((now_hour + float(now_minute / 60) >= 8.83333) and (now_hour < 21)) else '0'            #change
                #flag=input("flag :")
                if(shift == ''):
                    shift = flag
                # Temp __________---------__________---------__________---------
                
                # converting as 100 base
                timenow = now_hour + float(now_minute / 60)
                
                # For check check-in / out verification 
                current_time = now.strftime("%H:%M")	
                current_time_obj = datetime.strptime(current_time, "%H:%M").time()
                
                # Check if RFID matches and update status
                mode = "day" if flag == '1' else "night"
                print("mode : "+ mode)
                
                # Checking shift is changing-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-
                
                if (shift != flag):
                    #koth=now.month                                             #change
                    totalhour[0]=datetime.now().strftime("%D")
                    print("stored text month ",a)
                    koth = str(input("current month:"))
                    a=str(a)
                    filenameday = "attendance_day" + a + ".csv"
                    filenamenight = "attendance_night" + a + ".csv"
                    # Checking new month-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_
                    if a != koth:
                        # Writing total hours
                        try:
                            maketotal_hours("day",a)
                            maketotal_hours("night",a)
                        except :
                            pass
                        #a = now.month
                        a = input("Month after change asign : ")
                        a = str(a)
                        with open("monthfinder.txt","w") as file:
                            file.write(str(a))
                        filenameday = "attendance_day" + a + ".csv"
                        filenamenight = "attendance_night" + a + ".csv"

                        try:
                            with open(filenameday, 'x', newline='') as file:
                                writer = csv.writer(file)
                                writer.writerow(namelist)
                        except FileExistsError:
                            pass  # If file exists, do nothing
                        try:
                            with open(filenamenight, 'x', newline='') as file:
                                writer = csv.writer(file)
                                writer.writerow(namelist)
                        except FileExistsError:
                            pass  # If file exists, do nothing
                                            # Append attendance data
                    # Checking new month-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_
                    if(flag == '0'):
                        try:
                            with open(filenameday, 'x', newline='') as file:
                                writer = csv.writer(file)
                                writer.writerow(namelist)
                                writer.writerow(totalhour)
                        except FileExistsError:
                            with open(filenameday, 'a', newline='') as file:
                                writer = csv.writer(file)
                                writer.writerow(totalhour)
                    if(flag == '1'):
                        try:
                            with open(filenamenight, 'x', newline='') as file:
                                writer = csv.writer(file)
                                writer.writerow(namelist)
                                writer.writerow(totalhour)
                        except FileExistsError:
                            with open(filenamenight, 'a', newline='') as file:
                                writer = csv.writer(file)
                                writer.writerow(totalhour)
                    
                    
                        
                    with open("temptimein.csv", 'w', newline='') as file:
                        writer = csv.writer(file)
                        writer.writerow('')

                    with open("temptimeout.csv", 'w', newline='') as file:
                        writer = csv.writer(file)
                        writer.writerow('')
                        
                    with open("temptimetotal.csv", 'w', newline='') as file:
                        writer = csv.writer(file)
                        writer.writerow('')
                    if (1 in p):
                        for i in range(len(p)):
                            if p[i] == 1:
                                sleep(0.1)
                                
                                # Send Email
                                setemailpara(emaillist[i], serial[i], namelist[i+1], timein[i],1,mode)
                                setemailpara(emaillist[i], serial[i], namelist[i+1], timein[i],0,mode)
                                p[i]=0
                    timein = [''] * (len(RFID))
                    timeout = [''] * (len(RFID))
                    totalhour = [0] * (len(RFID)+1)
                    shift = flag
                    
                # Checking shift is changing-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-
                
                
                # Calculating check in and out-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_
                if (flag == '1'):                               # For day
                
                    # For Day Check-in 
                    for i in range(len(RFID)):
                        if( rfid == RFID[i] and p[i] == 0):
                            p[i] = 1
                            flagday = datetime.strptime(current_time, "%H:%M").time()
                            timein[i] = float(timenow)
                            print("time in",timein[i])
                            timecheckin(timein)
                            tin=timein[i]
                            
                            
                    # For Day Check-out
                    for i in range(len(RFID)):
                        if(rfid == RFID[i] and p[i] == 1 and  flagday != current_time_obj):
                            p[i]=0
                            timeout[i] = float(timenow)
                            print("timeout",timeout[i])
                            timecheckout(timeout)
                            hours = timeout[i] - timein[i]
                            current_day = datetime.today().strftime('%A')
                            if (current_day == "Sunday"):
                                pass
                            else:
                                if(hours >= 5):
                                    hours = float(hours)-1
                            totalhour[i+1] = float(totalhour[i+1]) + hours
                            print(totalhour)
                            print("totalhour[",i+1,"]",totalhour[i+1])
                            timechecktotal(totalhour)
                            tout=timeout[i]
                            tth=totalhour[i+1]
                            
                            
                else:                                   # For night
                    # For Night Check in
                    for i in range((len(RFID))):
                        if( rfid == RFID[i] and p[i] == 0):
                            p[i] = 1
                            timein[i] = float(timenow)
                            flagnight = datetime.strptime(current_time, "%H:%M").time()
                            print("time in",timein[i])
                            timecheckin(timein)
                            tin=timein[i]
                            
                    # For Night Check out
                    for i in range((len(RFID))):
                        if(rfid == RFID[i] and p[i] == 1 and  flagnight != current_time_obj):
                            p[i]=0
                            timeout[i] = float(timenow)
                            print("timeout",timeout[i])
                            timecheckout(timeout)
                            if(timein[i] > timeout[i]):
                                hours = float(24 - timein[i]) + float(timeout[i])
                            else:
                                hours = float(timeout[i]) - float(timein[i])
                            hours = float(hours)
                            totalhour[i+1] = float(totalhour[i+1])+hours
                            print("totalhour[",i+1,"]",totalhour[i+1])
                            print(totalhour)
                            timechecktotal(totalhour)
                            tout=timeout[i]
                            tth=totalhour[1+i]
                # Calculating check in and out-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_
                
                
            for i in range(len(RFID)):
                if(rfid==RFID[i]):
                    name=namelist[i+1]
            update_labels(name,rfid,tin,tout,tth,mode)

except KeyboardInterrupt:
    #koth=now.month                                             #change
    totalhour[0]=datetime.now().strftime("%D")
    print("stored text month ",a)
    koth = str(input("current month:"))
    a=str(a)
    filenameday = "attendance_day" + a + ".csv"
    filenamenight = "attendance_night" + a + ".csv"
    # Checking new month-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_
    if a != koth:
        # Writing total hours
        try:
            maketotal_hours("day",a)
            maketotal_hours("night",a)
        except :
            pass
        #a = now.month
        a = input("Month after change asign : ")
        a = str(a)
        with open("mouthfinder.txt","w") as file:
            file.write(str(a))
        filenameday = "attendance_day" + a + ".csv"
        filenamenight = "attendance_night" + a + ".csv"

        try:
            with open(filenameday, 'x', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(namelist)
        except FileExistsError:
            pass  # If file exists, do nothing
        try:
            with open(filenamenight, 'x', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(namelist)
        except FileExistsError:
            pass  # If file exists, do nothing
                            # Append attendance data
    # Checking new month-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_
    if(flag == '0'):
        try:
            with open(filenameday, 'x', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(namelist)
                writer.writerow(totalhour)
        except FileExistsError:
            with open(filenameday, 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(totalhour)
    if(flag == '1'):
        try:
            with open(filenamenight, 'x', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(namelist)
                writer.writerow(totalhour)
        except FileExistsError:
            with open(filenamenight, 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(totalhour)
    
    
        
    with open("temptimein.csv", 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow('')

    with open("temptimeout.csv", 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow('')
        
    with open("temptimetotal.csv", 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow('')
    if (1 in p):
        for i in range(len(p)):
            if p[i] == 1:
                sleep(0.1)
                
                # Send Email
                setemailpara(emaillist[i], serial[i], namelist[i+1], timein[i],1,mode)
                setemailpara(emaillist[i], serial[i], namelist[i+1], timein[i],0,mode)
                p[i]=0
    timein = [''] * (len(RFID))
    timeout = [''] * (len(RFID))
    totalhour = [0] * (len(RFID)+1)
    shift = flag
    #ser.close()
