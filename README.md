
# Getting-Started-with-Raspberrypi

A repository for the start of my journey towards embedded systems starting from Raspberry Pi programming.  
This repository strictly contains the basic stuff that helped me get used to Pi.

---


## 📑 Table of Contents
- To Get Started
- [Process I Followed](#-process-i-followed)
  - [Step 1: Get Familiar with the Pi Model](#get-familiar-with-the-pi-model)
  - [Step 2: Format SD Card and Install Pi OS](#format=-the-sd-card-and-burn-the-pi-os-into-the-sd-card)
  - [Step 3: Run the Pi (SSH or Direct Setup)](#steps-to-access-raspberry-pi-via-ssh)
- Running the Projects


---

## 🛠 To Get Started
There is a step-by-step process that needs to be followed when getting started with Raspberry Pi.  
**Note:** The version of Raspberry Pi that I'm using is **Raspberry Pi 4 Model B**. The software heavily depends on the Pi model and SD card storag

---

## 🔍 Process I Followed

***Here I am going to write the process that I followed with Raspberry Pi 4 Model B.***

### **Step 1: Get Familiar with the Pi Model**
- It is very essential that you understand your Pi model since the software heavily depends on the hardware.
- Research about the model of Pi that you have and know what type of things you need to move forward.

---

### **Step 2: Format the SD Card and Burn the Pi OS into the SD Card**
- When first operating, Pi searches for the OS. Hence, installing the Pi OS into the SD card is very essential.
- For a more detailed way to install the OS, check the official page of Raspberry Pi:  
  [Getting Started with Raspberry Pi](https://www.raspberrypi.com/documentation)

### **Step 3: Run the Pi with SSH or monitor, keyboard and mouse.**
There are two options for using Pi:

**Option 1: Headless Setup / SSH (Which I did)**
- Enable SSH and connect to your Pi remotely from your computer.

**Option 2: Direct Setup**
- Connect monitor, mouse, and keyboard to Pi to complete the setup.

---

## 🔐 How to Access Raspberry Pi via SSH
SSH allows you to access Pi remotely from your own personal computer.  
After enabling SSH during Pi OS setup, follow these steps:

### **Things to Remember**
- The username and password for the Pi that you chose during setup.
- The network that you chose during setup. The Pi will not run unless it is connected to that specific network (though it can be changed later).

---

### **Steps to Access Raspberry Pi via SSH**

**Step 1: Find the IP Address of the Pi**
- You can find the IP of Pi by running a simple command in PowerShell or Command Prompt:
    ```bash
    ping raspberrypi.local -4
    ```
This will give you the IP for your Pi.

---

**Step 2: Connect to the Pi**
- After getting the IP, run the following command:
    ```bash
    ssh <username>@<IP-Address>
    ```
Replace `<username>` with the username you assigned during setup and `<IP-Address>` with the IP address you got from the previous step.

- It will ask for a password. This is the password that was assigned during the setup.  
**Note:** You cannot view the password while entering it.

---

## ▶ Running the Projects

*Once the Pi is ready:*
1. Clone this repository:
    ```bash
    git clone https://github.com/your-username/Getting-Started-with-Raspberrypi
    cd Getting-Started-with-Raspberrypi
    ```
2. Once inside the folder, use the following command to run the program:
    ```bash
    python3 main.py
    ```
*(Replace `main.py` with the name of the program you want to run.)*

---
