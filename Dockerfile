FROM python:3.11

WORKDIR /usr/src/app

# Copy requirements and install dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project
COPY . .

# Set environment variables
ENV PYTHONPATH=/usr/src/app

# Default command - can be overridden when running the container
CMD ["python", "--version"]
