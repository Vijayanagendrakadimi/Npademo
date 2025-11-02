# Deployment Guide

This guide covers deploying the NPA AI Chatbot to production.

## Deployment Options

### Option 1: Render (Recommended for MVP)

#### Backend Deployment

1. **Prepare for Deployment**

Create `render.yaml` in project root:

```yaml
services:
  - type: web
    name: npa-chatbot-backend
    env: python
    buildCommand: "cd backend && pip install -r requirements.txt && python ingestion/crawler.py && python ingestion/vectorize.py"
    startCommand: "cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT"
    envVars:
      - key: OPENAI_API_KEY
        sync: false
      - key: PYTHON_VERSION
        value: 3.9.0
```

2. **Deploy to Render**

- Push code to GitHub
- Go to https://render.com
- Click "New +" → "Web Service"
- Connect your GitHub repository
- Select the `npa-chatbot-backend` service
- Add environment variables in Render dashboard
- Click "Create Web Service"

3. **Set Environment Variables**

In Render dashboard, add:
```
OPENAI_API_KEY=your-key
USE_FAISS=true
ALLOWED_ORIGINS=https://your-frontend-url.com
```

#### Frontend Deployment

1. **Update API URL**

Edit `frontend/src/components/ChatWidget.jsx`:

```javascript
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'
```

Create `frontend/.env.production`:
```
VITE_API_URL=https://your-backend-url.onrender.com
```

2. **Deploy to Vercel**

```bash
cd frontend
npm install -g vercel
vercel --prod
```

Or use Vercel GitHub integration.

#### ERP Mock Deployment

Deploy separately on Render:

```yaml
services:
  - type: web
    name: npa-erp-mock
    env: python
    buildCommand: "cd erp-mock && pip install -r requirements.txt"
    startCommand: "cd erp-mock && gunicorn app:app"
```

### Option 2: AWS EC2

#### 1. Launch EC2 Instance

- Ubuntu 22.04 LTS
- t2.medium or larger
- Open ports: 22, 80, 443, 8000

#### 2. SSH and Setup

```bash
ssh -i your-key.pem ubuntu@your-ec2-ip

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3.9 python3-pip python3-venv -y

# Install Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install nodejs -y

# Install Nginx
sudo apt install nginx -y
```

#### 3. Clone and Setup

```bash
git clone https://github.com/your-repo/npa-chatbot.git
cd npa-chatbot

# Backend setup
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env file
nano .env
# Add your environment variables

# Run ingestion
python ingestion/crawler.py
python ingestion/vectorize.py
```

#### 4. Create Systemd Services

**Backend Service** (`/etc/systemd/system/npa-backend.service`):

```ini
[Unit]
Description=NPA Chatbot Backend
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/npa-chatbot/backend
Environment="PATH=/home/ubuntu/npa-chatbot/backend/venv/bin"
ExecStart=/home/ubuntu/npa-chatbot/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

**ERP Mock Service** (`/etc/systemd/system/npa-erp.service`):

```ini
[Unit]
Description=NPA ERP Mock
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/npa-chatbot/erp-mock
Environment="PATH=/home/ubuntu/npa-chatbot/erp-mock/venv/bin"
ExecStart=/home/ubuntu/npa-chatbot/erp-mock/venv/bin/python app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Start services:

```bash
sudo systemctl daemon-reload
sudo systemctl enable npa-backend npa-erp
sudo systemctl start npa-backend npa-erp
sudo systemctl status npa-backend
```

#### 5. Configure Nginx

Create `/etc/nginx/sites-available/npa-chatbot`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    # Frontend
    location / {
        root /home/ubuntu/npa-chatbot/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

Enable and restart:

```bash
sudo ln -s /etc/nginx/sites-available/npa-chatbot /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 6. SSL Certificate

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

### Option 3: Railway

1. **Install Railway CLI**

```bash
npm install -g @railway/cli
railway login
```

2. **Deploy Backend**

```bash
cd backend
railway init
railway up
```

3. **Add Environment Variables**

```bash
railway variables set OPENAI_API_KEY=your-key
railway variables set USE_FAISS=true
```

## WhatsApp Production Setup

### Using Twilio

1. **Upgrade to Twilio Production**

- Verify your business
- Request WhatsApp Business Profile
- Get approved number

2. **Configure Webhook**

In Twilio Console:
- Set webhook URL to: `https://your-domain.com/api/whatsapp/webhook`
- Method: POST

### Using Meta Cloud API (Alternative)

1. **Create Meta App**

- Go to https://developers.facebook.com
- Create Business App
- Add WhatsApp product

2. **Get Credentials**

- Phone Number ID
- WhatsApp Business Account ID
- Access Token

3. **Update Backend**

Modify `backend/app/whatsapp.py` to use Meta API instead of Twilio.

## Database Migration

### PostgreSQL Setup

1. **Create Database**

```bash
# On your server or use managed service (AWS RDS, Render PostgreSQL)
sudo apt install postgresql postgresql-contrib
sudo -u postgres createdb npa_chatbot
```

2. **Update Configuration**

In `.env`:
```
DATABASE_URL=postgresql://user:password@localhost/npa_chatbot
```

3. **Run Migrations**

```bash
cd backend
alembic upgrade head
```

## Vector Database - Pinecone

### Switch to Pinecone (Cloud)

1. **Create Pinecone Account**

- Go to https://www.pinecone.io
- Create index: `npa-knowledge`
- Dimension: 1536 (for OpenAI embeddings)

2. **Update Configuration**

In `.env`:
```
USE_FAISS=false
PINECONE_API_KEY=your-pinecone-key
PINECONE_ENVIRONMENT=us-east-1-aws
PINECONE_INDEX_NAME=npa-knowledge
```

3. **Re-run Ingestion**

```bash
python ingestion/vectorize.py
```

## Monitoring & Logging

### Add Sentry (Error Tracking)

```bash
pip install sentry-sdk
```

In `backend/app/main.py`:

```python
import sentry_sdk

sentry_sdk.init(
    dsn="your-sentry-dsn",
    traces_sample_rate=1.0,
)
```

### Add Logging

Use Loguru (already in requirements):

```python
from loguru import logger

logger.add("logs/app.log", rotation="500 MB")
```

## Performance Optimization

### 1. Caching

Add Redis for session caching:

```bash
pip install redis
```

### 2. Load Balancing

Use Nginx or AWS ALB for multiple backend instances.

### 3. CDN

Use Cloudflare or AWS CloudFront for frontend assets.

## Security Checklist

- [ ] Use HTTPS everywhere
- [ ] Set strong SECRET_KEY
- [ ] Enable rate limiting
- [ ] Validate all inputs
- [ ] Use environment variables for secrets
- [ ] Enable CORS only for trusted origins
- [ ] Regular security updates
- [ ] Monitor API usage
- [ ] Implement authentication for admin endpoints

## Cost Estimation (Monthly)

### Render (Starter Plan)
- Backend: $7/month
- ERP Mock: $7/month
- PostgreSQL: $7/month
- **Total: ~$21/month**

### AWS EC2
- t2.medium: ~$30/month
- RDS (small): ~$15/month
- **Total: ~$45/month**

### Additional Costs
- OpenAI API: ~$10-50/month (usage-based)
- Pinecone: Free tier or $70/month
- Twilio WhatsApp: ~$0.005/message
- Domain: ~$12/year

## Backup Strategy

### Database Backups

```bash
# PostgreSQL
pg_dump npa_chatbot > backup_$(date +%Y%m%d).sql

# Automate with cron
0 2 * * * /usr/bin/pg_dump npa_chatbot > /backups/backup_$(date +\%Y\%m\%d).sql
```

### Vector Database Backups

```bash
# FAISS
cp -r data/faiss_index backups/faiss_$(date +%Y%m%d)
```

## Rollback Plan

1. Keep previous deployment tagged in Git
2. Maintain database backups
3. Use blue-green deployment strategy
4. Test in staging before production

## Support & Maintenance

### Regular Tasks

- Monitor error logs daily
- Update dependencies monthly
- Review API costs weekly
- Backup data daily
- Security patches as needed

### Scaling Considerations

When traffic increases:
1. Upgrade server resources
2. Add load balancer
3. Implement caching
4. Use CDN for static assets
5. Consider serverless functions for peak loads

---

For questions or issues during deployment, refer to the main README.md or contact the development team.
