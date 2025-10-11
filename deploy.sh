#!/bin/bash

# Deployment script for Visura API on Ubuntu 22.04

echo "Starting deployment..."

# Update system
sudo apt update && sudo apt upgrade -y

# Install required packages
sudo apt install -y python3 python3-pip python3-venv nginx postgresql postgresql-contrib git

# Create project directory
sudo mkdir -p /var/www/visura-api
sudo chown -R $USER:$USER /var/www/visura-api

# Create virtual environment
cd /var/www/visura-api
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Create necessary directories
sudo mkdir -p /var/log/gunicorn
sudo mkdir -p /var/log/visura-api
sudo mkdir -p /var/run/gunicorn
sudo chown -R www-data:www-data /var/log/gunicorn
sudo chown -R www-data:www-data /var/log/visura-api
sudo chown -R www-data:www-data /var/run/gunicorn

# Copy project files
# (Copy your project files to /var/www/visura-api)

# Set up database
sudo -u postgres createdb visura_db
sudo -u postgres createuser visura_user
sudo -u postgres psql -c "ALTER USER visura_user PASSWORD 'your-password';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE visura_db TO visura_user;"

# Run Django migrations
python manage.py migrate --settings=VisuraAPI.settings_production

# Collect static files
python manage.py collectstatic --noinput --settings=VisuraAPI.settings_production

# Set up systemd service
sudo cp visura-api.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable visura-api
sudo systemctl start visura-api

# Set up Nginx
sudo cp nginx.conf /etc/nginx/sites-available/visura-api
sudo ln -s /etc/nginx/sites-available/visura-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

echo "Deployment completed!"
echo "Check service status with: sudo systemctl status visura-api"
echo "Check logs with: sudo journalctl -u visura-api -f"
