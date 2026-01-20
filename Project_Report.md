# Crime Rate Prediction – Web Based System
## Final Year Project Report

---

### Abstract
The **Crime Rate Prediction – Web Based System** is a real-time application designed to assist city police departments in proactively managing crime. By leveraging modern web technologies and machine learning, the system enables citizens to file complaints with live location data and allows police to monitor ongoing incidents in real-time. The core of the system is a predictive model that analyzes historical crime data to forecast high-risk zones, optimizing police patrol allocation. This report details the system's architecture, implementation, and the machine learning algorithms used to enhance public safety.

---

### 1. Introduction
In rapidly growing urban areas, traditional methods of crime reporting and manual record-keeping are becoming inefficient. Police departments often face challenges in responding swiftly to incidents and allocating resources effectively without data-driven insights. 

This project introduces a **Smart Crime Management System** that bridges the gap between citizens and law enforcement. It provides a platform for **real-time complaint registration**, **live FIR tracking**, and **automated alerts**. Furthermore, it integrates **Machine Learning (ML)** to analyze past crime patterns (time, location, and type) to predict future crime hotspots, enabling a transition from reactive to proactive policing.

---

### 2. Problem Statement
Existing manual systems suffer from several limitations:
- **Delayed Reporting**: Citizens must visit police stations to file complaints.
- **Lack of Transparency**: No real-time updates on FIR status for complainants.
- **Reactive Policing**: Resources are deployed only after a crime occurs.
- **Data Silos**: Crime data represents a valuable asset but is rarely analyzed for predictive insights.

This project addresses these issues by digitizing the entire workflow and applying predictive analytics to historical data.

---

### 3. Objectives & Goals
1.  **Real-Time Complaint Management**: Enable citizens to file complaints instantly with GPS location and media evidence.
2.  **Transparency**: Provide a tracking dashboard for citizens to view the status of their filed FIRs.
3.  **Proactive Alerts**: Send instant SMS/Email notifications to police officers for new high-priority incidents.
4.  **Crime Prediction**: Use ML algorithms to identify potential crime hotspots based on historical trends.
5.  **Data Visualization**: assist officials with heatmaps and statistical reports for better decision-making.

---

### 4. Real-Time System Architecture

The system operates on a **Client-Server Architecture**:

- **Client Side**:
    - **Citizens**: Access the web portal to register, log in via OTP, and file complaints.
    - **Police/Admin**: Access a secure dashboard to view live alerts, update case statuses, and view predictions.
- **Server Side**:
    - **Django Backend**: Handles HTTP requests, authentication, and business logic.
    - **Database**: Stores user profiles, complaints, evidence, and historical crime datasets.
    - **ML Engine**: A separate module (integrated via Python libraries) that processes data and returns prediction results to the backend.
    - **External APIs**: Google Maps API for location plotting and an SMS Gateway for notifications.

#### Data Flow Diagram (DFD) Description
1.  **Level 0**: User sends complaint data -> System -> Stores in DB -> Sends Alert to Police -> Police updates status -> System notifies User.
2.  **Level 1 (Prediction)**: Admin requests prediction -> System fetches historical data -> ML Model processes data -> Returns Hotspot Coordinates -> Displayed on Map.

#### Use Case Diagram Overview
- **Citizen Actors**: Register, Login, File Complaint (w/ Location), Upload Evidence, View Status.
- **Police Actors**: detailed Case View, Update Status, View Live Map.
- **Admin Actors**: Manage Users, View Analytics, Generate Reports, Train ML Model.

---

### 5. Module-Wise Explanation

#### A. Citizen Module
- **Registration**: Secure sign-up using Mobile OTP.
- **File Complaint**: A form capturing Description, Crime Type, and automatically fetching **Live GPS Coordinates**. Support for uploading images/videos as evidence.
- **Status Tracking**: A timeline view showing the current stage of the FIR (Registered -> Investigation -> Closed).

#### B. Police Station Module
- **Live Dashboard**: Real-time list of incoming complaints, sorted by urgency and time.
- **Case Management**: Interface to update the status of a case.
- **Crime Mapping**: Integration with **Google Maps** to plot crime locations visually.

#### C. Admin (Head Office) Module
- **Analytics**: Charts showing crime trends over months/years.
- **Hotspot Prediction**: Visualization of predicted high-risk areas.
- **Reporting**: Exportable PDF/Excel reports for official meetings.

---

### 6. Machine Learning Details

#### Dataset
- **Source**: Past 5–10 years of city crime records.
- **Features (Input)**:
    - `Time`: Hour of day, Day of week, Month.
    - `Location`: Latitude, Longitude.
    - `Crime_Type`: IPC Sections (e.g., 379 for Theft, 302 for Murder).
- **Target (Output)**:
    - `Crime_Probability`: Likelihood of a specific crime in a given area.
    - `Hotspot_Cluster`: High-risk geographic zones.

#### Algorithms Implemented
1.  **Logistic Regression**: Used for binary classification (e.g., Will a crime occur? Yes/No). Good baseline.
2.  **Decision Tree**: Useful for understanding the hierarchy of factors leading to a crime (e.g., "If Time > 10PM AND Location = Downtown...").
3.  **Random Forest**: An ensemble of Decision Trees. used for higher accuracy and to prevent overfitting. It provides the most robust predictions for this system.

---

### 7. Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap (Responsive UI).
- **Backend**: Python 3, Django Web Framework.
- **API Framework**: Django REST Framework (for mobile app integration).
- **Database**: PostgreSQL (Production) or MySQL.
- **Mapping**: Google Maps JavaScript API.
- **Notifications**: Twilio (SMS) / SMTP (Email).
- **Hosting**: AWS EC2 / Azure.

---

### 8. Security Considerations
- **Role-Based Access Control (RBAC)**: Strict separation between Citizen, Police, and Admin permissions using Django's built-in auth system.
- **Data Encryption**: Passwords hashed using PBKDF2. HTTPS enforced for data transmission.
- **Digital Evidence**: Media files stored securely allowing only authorized personnel to view.

---

### 9. Advantages & Limitations

**Advantages**:
- Reduces response time significantly.
- Increases public trust through transparency.
- Data-driven resource allocation saves costs.

**Limitations**:
- Dependency on internet connectivity.
- Accuracy of predictions depends heavily on the quality of historical data.

---

### 10. Future Scope
- **Mobile App**: Developing a dedicated Android/iOS app.
- **CCTV Integration**: Real-time feed analysis using Computer Vision.
- **SOS Panic Button**: Instant distress signal feature for citizens.

---

### 11. Conclusion
The "Crime Rate Prediction – Web Based System" effectively modernizes the traditional policing infrastructure. By combining real-time web capabilities with the predictive power of machine learning, it offers a robust solution for crime management. The system not only empowers citizens but also provides law enforcement with the strategic tools needed to maintain law and order effectively in a digital age.
