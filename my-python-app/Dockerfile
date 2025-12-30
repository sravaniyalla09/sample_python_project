# 1. Use an official lightweight Python image
FROM python:3.11-slim

# 2. Set the working directory inside the container
WORKDIR /app

COPY . /app
# 3. Copy only requirements first (Optimizes building speed)
COPY requirements.txt app/

# 4. Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your application code
COPY . /app

# 6. Command to run your app
CMD ["python", "app.py"]
