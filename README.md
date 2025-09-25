# Flask AWS Docker Deployment

![Project Banner](https://via.placeholder.com/800x200.png?text=Flask+AWS+Docker+Deployment)

## 🚀 Project Overview
This is a beginner-level **DevOps project** demonstrating the deployment of a **Python Flask application** using **Docker** on **AWS EC2**.  
It covers containerization, cloud deployment, and basic Linux CLI commands.

---

## 🛠️ Technology Stack
- **Backend:** Python Flask  
- **Containerization:** Docker  
- **Cloud Platform:** AWS EC2 (Free Tier)  
- **OS:** Amazon Linux 1/2  
- **Tools:** Git, GitHub, Terminal/SSH

---

## 🌐 Endpoints
| Endpoint | Description |
|----------|-------------|
| `/`      | Welcome message |
| `/health` | Health check (status ok) |
| `/about` | App information (author, version) |


---

## 💻 Installation & Setup

### Prerequisites
- Docker installed locally (optional for local testing)  
- Git installed  
- AWS EC2 instance (Free Tier recommended)  

### Local Run
```bash
# Clone repository
git clone https://github.com/itsMisbah/flask-aws-app.git
cd flask-aws-app

# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

# Run Flask app locally
python app.py
