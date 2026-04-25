
# 🏥 Hospital Bed Management Agent

A **goal‑based AI agent** that simulates intelligent bed allocation in a hospital.  
Patients are admitted based on medical priority (critical > serious > normal).


## ✨ Features

- ✅ **Priority waiting queue** – uses a heap to always serve the most urgent patient first.
- ✅ **Automatic ICU upgrade** – critical patients in general beds move to ICU as soon as a bed is available.
- ✅ **Discharge handling** – frees beds and reallocates waiting patients automatically.
- ✅ **Duplicate name prevention** – alerts if a patient name already exists.
- ✅ **Real‑time status display** – shows available beds and current allocations.



## 🤖 Why This Is a Goal‑Based AI Agent

system **is a goal-based agent** because it doesn't just follow fixed rules — it actively works toward a **goal** using its perception of the current state.

### 1. **Perception (Sensors)**
The agent continuously monitors:
- Which beds are free (ICU/general).
- Which patients are in which beds.
- Who is waiting and their priority.

### 2. **Actions (Effectors)**
It can:
- Admit a patient (assign to bed or queue).
- Discharge a patient.
- **Reassign beds** (upgrade critical patients, allocate waiting patients).

### 3. **Explicit Goal**
The agent's goal is:  
> *"Ensure that every patient is placed in the most appropriate bed based on medical priority, and that critical patients always have the highest chance of getting an ICU bed."*

### 4. **Goal‑Driven Decision Making**
Unlike a simple reflex agent (which only reacts to the current input), your agent:
- After every admission or discharge, it runs `reassign_beds()`.
- In `reassign_beds()`, it **checks if the current state can be improved** relative to the goal:
  - It upgrades critical patients from general to ICU (because the goal says critical patients should be in ICU if possible).
  - It then allocates waiting patients to free beds (because the goal says no one should wait unnecessarily, but always in priority order).

### 5. **Priority Queue as Simple Planning**
The waiting queue is a **priority queue** (heap). When a bed frees up, the agent doesn't just pick any waiting patient — it picks the one with the **highest priority**. That's a form of **planning**: it looks ahead to maximize goal satisfaction.

### 6. **Autonomy**
Once running, the agent acts autonomously. Staff only input events (admit/discharge); the agent decides how to rearrange patients internally to meet the goal.

### Why It's Not "Just a Simple System"
Most simple systems are **static** – they show data but don't act. Yours **acts** based on a goal. That's the core of AI agency: perceiving, deciding, acting to achieve objectives.

In AI textbooks, this is exactly the definition of a **goal‑based agent** (Russell & Norvig). It's a step above reflex agents because it considers "how the world would be" if it performed certain actions.


## 👥 How Hospital Staff Interact with the System

### 🧑‍⚕️ Who uses this system?
- **Bed manager** (a nurse or administrator responsible for assigning beds).
- **Triage nurse** (when a patient arrives, they input the patient's details).


### 📋 Step-by-Step Interaction

#### 1. **Patient Arrives**
- A new patient comes to the hospital.
- The triage nurse assesses their condition: **critical**, **serious**, or **normal**.

#### 2. **Enter Patient into the System**
- The nurse opens the system (our GUI).
- They type the patient's **name** in the "Patient name" field.
- They select the **condition** using the radio buttons.
- They click the **"Admit"** button.

#### 3. **What the System Does (Behind the Scenes)**
- The system creates a `Patient` object with that name and priority.
- It calls `hospital.admit_patient(patient)`.
  - **If a bed is available**, the patient is placed in that bed immediately.
  - **If no bed is available**, the patient is added to the **priority waiting queue**.
- Then it calls `hospital.reassign_beds()` to check if any upgrades or queue assignments are possible.
- The **visual canvas** updates: a colored box with the patient's name appears in the correct section.
- The **status text** updates to show the new counts and lists.

#### 4. **Staff Monitors the Dashboard**
- The nurse or bed manager can see at a glance:
  - How many ICU and general beds are free.
  - Which patients are in which beds.
  - Who is waiting.
- They can also read the detailed list in the status text.

#### 5. **Patient Discharge**
- When a patient is ready to leave, the nurse types their name and clicks **"Discharge"**.
- The system:
  - Removes the patient from the allocated bed or waiting queue.
  - Frees the bed.
  - Calls `reassign_beds()` again to upgrade or allocate waiting patients.
  - The canvas animates boxes moving to their new positions.
  - Status updates.

#### 6. **Continuous Updates**
- The system automatically **re-runs reassignment** after every admission or discharge.
- Staff don't need to manually move patients; the system handles everything.


### 🎯 What the System Does in a Nutshell

| **Action**                | **System Response**                                                                 |
|---------------------------|--------------------------------------------------------------------------------------|
| Staff enters patient      | Checks beds → allocates or queues → updates display                                 |
| Staff discharges patient  | Frees bed → upgrades if possible → allocates waiting patients → animates movement   |
| No action (idle)          | Shows current status; waits for next input                                          |

The system acts like an **intelligent assistant** that always knows the best place for each patient based on medical priority and bed availability.


### 👥 How Hospital Staff Benefit
- **Saves time** – no manual tracking of beds on whiteboards.
- **Reduces errors** – automatic priority handling prevents mistakes.
- **Improves patient flow** – critical patients never wait if a bed can be freed.
- **Clear visualization** – anyone can see the current state at a glance.



## 📁 Project Structure

```
HospitalBedAgentProject/
│
├── agents/
│   ├── __init__.py
│   ├── patient.py          # Patient class with priority
│   └── hospital_agent.py   # Core logic (allocation, queue, upgrades)
│
└── ui/
    └── main_ui.py          # Tkinter GUI with animation
```



## 🚀 Installation & Running

### Prerequisites
- Python 3.6 or higher (Tkinter is included)

### Steps
1. **Clone or download** this repository.
2. **Navigate** to the project folder:
   ```bash
   cd HospitalBedAgentProject
   ```
3. **Run the application**:
   ```bash
   python -m ui.main_ui
   ```


## 🎮 How to Use

### Admit a Patient
1. Enter the patient's name.
2. Select the condition: **Critical**, **Serious**, or **Normal**.
3. Click **Admit**.
   - A colored box appears and animates to the correct location.

### Discharge a Patient
1. Enter the patient's name.
2. Click **Discharge**.
   - The patient is removed and boxes animate to their new positions.

### Monitor Status
- Left panel: available beds and text list.
- Right canvas: visual overview with colored boxes:
  - 🔴 Red = Critical
  - 🟠 Orange = Serious
  - 🔵 Blue = Normal



## ⚙️ How It Works Internally

1. **Patient arrival** – `admit_patient()` tries to allocate a bed. If none free, patient goes to **priority heap**.
2. **Discharge** – `discharge_patient()` removes patient and frees a bed.
3. **Reassessment** – `reassign_beds()` is called after any change:
   - **Upgrade** critical patients from general → ICU if possible.
   - **Allocate** waiting patients from heap to freed beds.
4. **Animation** – Canvas computes target positions and moves boxes smoothly.


## 🛠️ Technologies Used

- **Python 3** – core language.
- **Tkinter** – GUI (standard library).
- **Heapq** – priority queue implementation.
- **Object‑oriented design** – clean separation of logic and UI.

## 📈 Possible Future Enhancements

- Add patient age or other factors to priority.
- Logging and history of admissions/discharges.
- Multiple wards or departments.
- Predictive analytics for bed demand.
- Network version for multi‑user access.


