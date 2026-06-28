# Selenium + Kubernetes Test Automation Framework

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/Selenium-4.21-green.svg" alt="Selenium">
  <img src="https://img.shields.io/badge/Kubernetes-v1.28+-orange.svg" alt="Kubernetes">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
</p>

## 📋 Table of Contents
- [Overview](#-overview)
- [Architecture](#️-architecture)
- [Prerequisites](#-prerequisites)
- [Project Structure](#-project-structure)
- [Core Kubernetes Concepts](#-core-kubernetes-concepts)
- [Setup Guide](#-setup-guide)
- [Running Tests](#-running-tests)
- [CI/CD with Jenkins](#-cicd-with-jenkins)
- [Scaling](#-scaling)
- [Troubleshooting](#-troubleshooting)
- [Best Practices](#️-best-practices)

---

## 🎯 Overview

This project demonstrates enterprise-grade **Selenium WebDriver test automation** running on **Kubernetes** using Docker containers. It provides a scalable, isolated, and reproducible testing environment for automated web application tests.

### Key Features

✅ **Page Object Model (POM)** - Clean separation of locators, pages, and tests  
✅ **Self-contained Test Environment** - Each test run runs in an isolated container  
✅ **Persistent Reports** - HTML + Allure reports stored in PVC for historical analysis  
✅ **Dynamic Scaling** - Scale test nodes based on parallel execution needs  
✅ **CI/CD Ready** - Jenkins pipeline for automated test execution  
✅ **Multi-Browser Support** - Chrome and Firefox node deployments  
✅ **Data-Driven Testing** - JSON / YAML / Excel test data support  
✅ **Environment Management** - Switch dev/staging/prod via single ENV variable  
✅ **Resource Management** - CPU/Memory limits for optimal cluster utilization  

---

## 🏗️ Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              JENKINS CI/CD PIPELINE                                         │
│  ┌──────────────┐   ┌────────────────┐   ┌──────────────────┐   ┌─────────────────────────┐ │
│  │  Git Repo    │   │  Build Image   │   │ Push to Registry │   │  Deploy to Kubernetes   │ │
│  │  (Source)    │──▶│  (Docker)      │──▶│  (Docker Hub)    │──▶│  (kubectl apply)       │ │
│  └──────────────┘   └────────────────┘   └──────────────────┘   └─────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────────────────┘
                                                  │
                                                  ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                         KUBERNETES CLUSTER                                                  │
│                                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────────────────────┐    │
│  │  Namespace: selenium-testing                                                        │    │
│  │                                                                                     │    │
│  │  ┌─────────────────┐  ┌──────────────────┐  ┌───────────────────────────────────┐   │    │
│  │  │  Selenium Hub   │  │  Chrome Node     │  │  Firefox Node                     │   │    │
│  │  │  Deployment     │  │  Deployment      │  │  Deployment                       │   │    │
│  │  │  (Grid Center)  │  │  (Browser Pool)  │  │  (Browser Pool)                   │   │    │
│  │  │                 │  │                  │  │                                   │   │    │
│  │  └────────┬────────┘  └────────┬─────────┘  └───────────────────────────────────┘   │    │
│  │           │                    │                                                    │    │
│  │           │                    │                                                    │    │
│  │           ▼                    ▼                                                    │    │
│  │  ┌────────────────────────────────────────────────────────────────────────────┐     │    │
│  │  │  Service: selenium-hub (Load Balancer & Discovery)                         │     │    │
│  │  │  Type: NodePort (Port 30444)                                               │     │    │
│  │  └────────────────────────────────────────────────────────────────────────────┘     │    │
│  │                                                                                     │    │
│  │  ┌─────────────────┐  ┌─────────────────────────────────────────────────────────┐   │    │
│  │  │  PVC            │  │  ConfigMap                                              │   │    │
│  │  │  (Reports)      │  │  (Grid Configuration)                                   │   │    │
│  │  └─────────────────┘  └─────────────────────────────────────────────────────────┘   │    │
│  │                                                                                     │    │
│  │  ┌───────────────────────────────────────────────────────────────────────────────┐  │    │
│  │  │  Test Runner Job (Batch)                                                      │  │    │
│  │  │  ┌─────────────────────────────────────────────────────────────────────────┐  │  │    │
│  │  │  │  Pod: Test Container                                                    │  │  │    │
│  │  │  │  - Runs pytest tests                                                    │  │  │    │
│  │  │  │  - Connects to Selenium Hub                                             │  │  │    │
│  │  │  │  - Generates HTML reports → PVC                                         │  │  │    │
│  │  │  └─────────────────────────────────────────────────────────────────────────┘  │  │    │
│  │  └───────────────────────────────────────────────────────────────────────────────┘  │    │
│  └─────────────────────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────────────────┘
                                                  │
                                                  ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              REPORT VISUALIZATION                                           │
│  ┌───────────────────────────────────────────────────────────────────────────────────────┐  │
│  │  Jenkins HTML Publisher / Report Viewer Pod / Local Copy                              │  │
│  └───────────────────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Component Flow

```
┌───────────────────────────────────────────────────────────────────────────────────────────┐
│                         SELENIUM GRID ARCHITECTURE                                        │
└───────────────────────────────────────────────────────────────────────────────────────────┘

                     ┌───────────────────────────────────────────────────────────┐
                     │                  SELENIUM HUB                             │
                     │  - Grid Router & Distributor                              │
                     │  - Session Creation & Management                          │
                     │  - Node Registration & Discovery                          │
                     │  - REST API (Port 4444)                                   │
                     └─────────────────────┬─────────────────────────────────────┘
                                           │
           ┌───────────────────────────────┼───────────────────────────────┐
           │                               │                               │
           ▼                               ▼                               ▼
    ┌───────────────┐              ┌───────────────┐              ┌───────────────┐
    │  Chrome Node  │              │ Firefox Node  │              │  Edge Node    │
    │  (Deployment) │              │ (Deployment)  │              │ (Deployment)  │
    │               │              │               │              │               │
    │  Browser      │              │  Browser      │              │  Browser      │
    │  Container    │              │  Container    │              │  Container    │
    │  - Chrome     │              │  - Firefox    │              │  - Edge       │
    │  - Sessions   │              │  - Sessions   │              │  - Sessions   │
    └──────┬────────┘              └──────┬────────┘              └──────┬────────┘
           │                              │                              │
           └──────────────────────────────┴──────────────────────────────┘
                                      │
                           ┌──────────▼──────────┐
                           │  Selenium Grid UI   │
                           │  (Port 4444/ui)     │
                           └─────────────────────┘
```

### Architecture Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| **Selenium Hub** | Central point for test execution, node management, and session distribution | selenium/hub:4.21.0 |
| **Chrome Node** | Chrome browser instances for parallel test execution | selenium/node-chrome:4.21.0 |
| **Firefox Node** | Firefox browser instances for parallel test execution | selenium/node-firefox:4.21.0 |
| **Test Runner** | Python test execution container that connects to Selenium Hub | Custom docker image |
| **Kubernetes Service** | Load balancer and service discovery for Selenium Hub | NodePort (30444) |
| **PVC** | Persistent storage for HTML reports across job runs | Kubernetes PVC (1Gi) |
| **ConfigMap** | Shared configuration for Selenium nodes | Kubernetes ConfigMap |
| **Kubernetes Job** | One-time execution pod that runs test suite and exits | Kubernetes batch/v1 Job |
| **Report Viewer** | Temporary pod for accessing reports from PVC | Custom pod with volume mount |

---

## ✅ Prerequisites

### Local Environment

| Tool | Version | Purpose |
|------|---------|---------|
| Docker Desktop | Latest | Container runtime with K8s |
| kubectl | v1.28+ | Kubernetes CLI |
| Python | 3.11+ | Test script execution |
| Jenkins | Latest | CI/CD automation |

### Kubernetes Cluster

- Kubernetes cluster with **ReadWriteOnce** PVC support
- Container runtime (Docker/Containerd/cri-o)
- Minimum 4GB RAM and 2 CPU cores

### Docker Registry

- Docker Hub or private registry (AWS ECR, GCR, etc.)
- Authenticated push access

---

## 📁 Project Structure

```
selenium-k8s-project/
│
├── config/                               # Configuration management
│   ├── __init__.py
│   ├── config.py                         # Central config loader (ENV-aware)
│   └── environments.json                 # Per-environment URLs, timeouts, hub
│
├── locators/                             # All element locators (By selectors only)
│   ├── __init__.py
│   ├── login_locators.py                 # the-internet.herokuapp.com locators
│   └── dashboard_locators.py             # SauceDemo login, inventory, cart, checkout
│
├── pages/                                # Page Object classes
│   ├── __init__.py
│   ├── base_page.py                      # Base class — wait helpers, click, type, screenshot
│   ├── login_page.py                     # the-internet login page
│   ├── saucedemo_login_page.py           # SauceDemo login page
│   ├── inventory_page.py                 # SauceDemo product listing page
│   ├── cart_page.py                      # SauceDemo cart page
│   ├── checkout_page.py                  # SauceDemo checkout page
│   └── dashboard_page.py                 # SauceDemo dashboard (sort, prices, logout)
│
├── utilities/                            # Reusable utility modules
│   ├── __init__.py
│   ├── driver_manager.py                 # WebDriver factory (Remote chrome/firefox)
│   ├── wait_utils.py                     # Explicit wait wrappers
│   ├── test_data_loader.py               # Unified loader — JSON / YAML / Excel
│   ├── excel_utils.py                    # openpyxl row reader
│   ├── json_utils.py                     # JSON load/write helpers
│   └── email_utils.py                    # SMTP report emailer
│
├── test_data/                            # External test data files
│   ├── __init__.py
│   ├── json/
│   │   ├── login_data.json               # Valid & invalid credential sets
│   │   └── checkout_data.json            # Users, locked user, shipping info
│   ├── yaml/
│   │   └── config_data.yaml              # Browsers, timeouts, retry config
│   └── excel/                            # Excel test data (place .xlsx files here)
│
├── tests/                                # Test files only — no sub-packages
│   ├── __init__.py
│   ├── conftest.py                       # Fixtures (driver, login_data, checkout_data) & hooks
│   ├── test_login.py                     # 6 login test cases
│   ├── test_checkout.py                  # 6 checkout test cases
│   └── test_dashboard.py                 # 6 dashboard test cases
│
├── reports/                              # All test output (auto-generated)
│   ├── html_reports/                     # pytest-html reports
│   ├── screenshots/                      # Auto-captured on test failure
│   ├── allure-results/                   # Allure raw results
│   └── logs/                             # Report-level logs
│
├── logs/                                 # pytest full run logs (pytest.log)
│
├── k8s/                                  # Kubernetes manifests
│   ├── namespace.yaml                    # Namespace definition
│   ├── configmap.yaml                    # Selenium Grid configuration
│   ├── selenium-hub-deployment.yaml      # Hub deployment
│   ├── selenium-hub-service.yaml         # Hub service (NodePort 30444)
│   ├── chrome-node-deployment.yaml       # Chrome node deployment
│   ├── firefox-node-deployment.yaml      # Firefox node deployment
│   ├── selenium-reports-pvc.yaml         # PVC for persistent reports
│   ├── report-viewer.yaml                # Pod for accessing reports
│   └── test-runner-job.yaml              # Batch job for test execution
│
├── docker/
│   └── Dockerfile                        # Test runner image
│
├── Jenkinsfile                           # CI/CD pipeline definition
├── pytest.ini                            # Pytest config — log_cli, log_file, markers
├── requirements.txt                      # Python dependencies
└── README.md                             # This file
```

### POM Layer Responsibilities

| Layer | Location | Responsibility |
|-------|----------|----------------|
| **Locators** | `locators/` | Element selectors only — `By.ID`, `By.CSS_SELECTOR`, etc. Never imported in tests |
| **Pages** | `pages/` | Page actions and assertions. Imports locators. Returns page objects on navigation |
| **Tests** | `tests/` | Test logic only. Calls page methods. Never touches locators or driver directly |
| **Utilities** | `utilities/` | Driver creation, waits, data loading, email. No Selenium test logic |
| **Config** | `config/` | All URLs, timeouts, paths. Reads from `environments.json` + env vars |
| **Test Data** | `test_data/` | External data files consumed via `TestDataLoader` — JSON, YAML, Excel |

---

## 🔑 Core Kubernetes Concepts

### 1. Namespace

**Purpose**: Isolates resources within the cluster

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: selenium-testing
  labels:
    name: selenium-testing
    environment: testing
```

**Usage**: All Selenium resources live in this namespace for easy management and cleanup.

---

### 2. ConfigMap

**Purpose**: Stores configuration data as key-value pairs

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: selenium-config
  namespace: selenium-testing
data:
  SE_EVENT_BUS_HOST: "selenium-hub"
  SE_EVENT_BUS_PUBLISH_PORT: "4442"
  SE_EVENT_BUS_SUBSCRIBE_PORT: "4443"
  SELENIUM_HUB: "http://selenium-hub:4444/wd/hub"
  GRID_DEBUG: "false"
```

**Used by**: Chrome and Firefox nodes to connect to the hub.

---

### 3. Service

**Purpose**: Exposes pods as network services

```yaml
apiVersion: v1
kind: Service
metadata:
  name: selenium-hub
  namespace: selenium-testing
spec:
  type: NodePort
  selector:
    app: selenium-hub
  ports:
  - name: web
    port: 4444
    targetPort: 4444
    nodePort: 30444
    protocol: TCP
```

**Functions**:
- DNS-based service discovery (`selenium-hub:4444`)
- NodePort access from outside cluster
- Load balancing across hub replicas

---

### 4. Deployment

**Purpose**: Manages pod lifecycle and scaling

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: selenium-hub
  namespace: selenium-testing
spec:
  replicas: 1
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    spec:
      containers:
      - name: selenium-hub
        image: selenium/hub:4.21.0
```

**Features**:
- Automatic pod restart on failure
- Rolling updates with zero downtime
- Resource limits and health checks

---

### 5. Job

**Purpose**: Runs tasks to completion

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: selenium-test-runner
  namespace: selenium-testing
spec:
  template:
    spec:
      containers:
      - name: test-runner
        image: dipankar2025/selenium-test-runner:latest
        command: ["pytest", "tests/"]
      restartPolicy: Never
  backoffLimit: 2
```

**Characteristics**:
- Runs tests and exits on completion
- Retries on failure (up to 2 times)
- Creates pods with test container

---

### 6. PersistentVolumeClaim (PVC)

**Purpose**: Request storage for persistent data

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: selenium-reports-pvc
  namespace: selenium-testing
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

**Why PVC?**: Kubernetes pods are ephemeral; PVC preserves reports after job completion.

---

## 🚀 Setup Guide

### Step 1: Docker Registry Setup

#### Option A: Using Docker Hub (Public Registry)

```bash
# Login to Docker Hub
docker login

# Build and tag image
docker build -t <your-username>/selenium-test-runner:latest -f docker/Dockerfile .

# Push to Docker Hub
docker push <your-username>/selenium-test-runner:latest
```

#### Option B: Using Private Registry

```bash
# Login to private registry
docker login registry.company.com

# Build and tag image
docker build -t registry.company.com/<your-username>/selenium-test-runner:latest -f docker/Dockerfile .

# Push to private registry
docker push registry.company.com/<your-username>/selenium-test-runner:latest
```

#### Create Kubernetes Registry Secret (for Private Registries)

```bash
# Create registry secret
kubectl create secret docker-registry regcred \
  --docker-server=registry.company.com \
  --docker-username=<username> \
  --docker-password=<password> \
  --docker-email=<email> \
  -n selenium-testing
```

Then update your deployment files to use the secret:

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: selenium-test-runner
spec:
  template:
    spec:
      imagePullSecrets:
      - name: regcred
      containers:
      - name: test-runner
        image: registry.company.com/<username>/selenium-test-runner:latest
```

### Step 2: Build the Test Runner Image

```bash
# Navigate to project directory
cd c:\Users\Dipankar\PycharmProjects\selenium-k8s-project

# Build Docker image (replace with your registry)
docker build -t <your-registry>/selenium-test-runner:latest -f docker/Dockerfile .
```

**What's in the image?**
- Python 3.11-slim base
- Selenium 4.21.0
- pytest 7.4.3 + pytest-html + allure-pytest
- Full POM framework (pages/, locators/, utilities/, config/, test_data/)
- Pre-configured reports/ and logs/ directories

---

### Step 3: Deploy Kubernetes Resources

```bash
# Create namespace
kubectl apply -f k8s/namespace.yaml

# Deploy ConfigMap (shared configuration)
kubectl apply -f k8s/configmap.yaml

# Deploy Selenium Hub

kubectl apply -f k8s/selenium-hub-service.yaml
kubectl apply -f k8s/selenium-hub-deployment.yaml

# Deploy browser nodes
kubectl apply -f k8s/chrome-node-deployment.yaml
kubectl apply -f k8s/firefox-node-deployment.yaml

# Deploy PVC (for report persistence)
kubectl apply -f k8s/selenium-reports-pvc.yaml

# Deploy report viewer pod
kubectl apply -f k8s/report-viewer.yaml
```

**Verify deployment**:

```bash
kubectl get pods -n selenium-testing
# Wait until all pods are Running/Completed
```

---

### Step 4: Verify Selenium Grid

```bash
# Check pods
kubectl get pods -n selenium-testing

# Port-forward to access Grid UI
kubectl port-forward svc/selenium-hub 4444:4444 -n selenium-testing

# Open in browser
# http://localhost:4444/ui
# http://127.0.0.1:4444
```

**Expected output**:
- Selenium Hub running
- Chrome nodes connected
- Firefox nodes connected

---

## 🧪 Running Tests

### Option 1: Run Tests Locally with pytest (against Kubernetes Selenium Grid)

Ensure the Selenium Grid is running in Kubernetes and port-forwarded:

```bash
# Port-forward Selenium Hub to localhost
kubectl port-forward svc/selenium-hub 4444:4444 -n selenium-testing
```

Run all tests:

```bash
pytest tests/
```

Run specific test file:

```bash
pytest tests/test_login.py
pytest tests/test_checkout.py
pytest tests/test_dashboard.py
```

Run with verbose output:

```bash
pytest tests/ -v
```

Run by marker (smoke / regression / sanity / negative):

```bash
pytest tests/ -m smoke
pytest tests/ -m regression
pytest tests/ -m sanity
pytest tests/ -m negative
```

Run against a specific environment:

```bash
ENV=staging pytest tests/
ENV=prod    pytest tests/
```

Run on a specific browser:

```bash
BROWSER=chrome  pytest tests/
BROWSER=firefox pytest tests/
```

Run tests in parallel (requires `pytest-xdist`):

```bash
pytest tests/ -n 4                  # 4 parallel workers
pytest tests/ -n auto               # auto-detect CPU count
```

Run with HTML report output:

```bash
pytest tests/ --html=reports/html_reports/report.html --self-contained-html
```

Run with Allure report:

```bash
pytest tests/ --alluredir=reports/allure-results
allure serve reports/allure-results
```

Run a specific test by name:

```bash
pytest tests/ -k "test_login"
```

Run with custom Selenium Hub URL:

```bash
SELENIUM_HUB=http://localhost:4444/wd/hub pytest tests/
```

---

### Option 2: Run Tests Inside Kubernetes (via Job)

Deploy and execute the test runner job directly in the cluster:

```bash
# Apply test job
kubectl apply -f k8s/test-runner-job.yaml

# Monitor execution logs in real-time
kubectl logs -f job/selenium-test-runner -n selenium-testing

# Wait for job completion
kubectl wait --for=condition=complete job/selenium-test-runner -n selenium-testing --timeout=600s

# Check job status
kubectl get job selenium-test-runner -n selenium-testing
```

Run tests on Chrome browser inside Kubernetes:

```bash
# Patch the job to target Chrome nodes
kubectl set env job/selenium-test-runner BROWSER=chrome -n selenium-testing
```

Run tests on Firefox browser inside Kubernetes:

```bash
# Patch the job to target Firefox nodes
kubectl set env job/selenium-test-runner BROWSER=firefox -n selenium-testing
```

Run tests in parallel inside Kubernetes (update `test-runner-job.yaml` args):

```yaml
args:
  - |
    pytest tests/ -n 4 --html="/reports/report.html" --self-contained-html
```

Re-run tests by deleting and reapplying the job:

```bash
kubectl delete job selenium-test-runner -n selenium-testing
kubectl apply -f k8s/test-runner-job.yaml
```

---

### Option 3: View Test Results

```bash
# List reports in the report viewer pod
kubectl exec -it report-viewer -n selenium-testing -- ls -la /reports

# Copy report to local machine
kubectl cp selenium-testing/report-viewer:/reports/report.html ./report.html

# Open in browser
start report.html
```

Direct copy from test runner pod:

```bash
# Get test runner pod name
POD_NAME=$(kubectl get pods -n selenium-testing -l job-name=selenium-test-runner -o jsonpath='{.items[0].metadata.name}')

# Copy all reports
kubectl cp $POD_NAME:/app/reports ./reports -n selenium-testing
```

---

## 🔄 CI/CD with Jenkins

### Jenkins Pipeline Flow

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                         JENKINS PIPELINE EXECUTION FLOW                                       │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘

    ┌─────────────┐     ┌─────────────────┐     ┌───────────────────┐     ┌───────────────────┐
    │   Checkout  │────▶│  Build Docker   │────▶│  Push to Registry │────▶│ Deploy Selenium   │
    │  Source Code│     │   Test Image    │     │  (Docker Hub)     │     │  Grid to K8s      │
    └─────────────┘     └─────────────────┘     └───────────────────┘     └─────────┬─────────┘
                                                                                   │
                                                                                   ▼
                                                                         ┌───────────────────┐
                                                                         │   Run Tests in    │
                                                                         │   Kubernetes Job  │
                                                                         └─────────┬─────────┘
                                                                                   │
                                                                                   ▼
                                                                         ┌───────────────────┐
                                                                         │ Collect & Publish │
                                                                         │    Results        │
                                                                         └─────────┬─────────┘
                                                                                   │
                                                                                   ▼
                                                                         ┌───────────────────┐
                                                                         │    Cleanup K8s    │
                                                                         │   Resources       │
                                                                         └───────────────────┘
```

### Pipeline Stages Overview

| Stage | Description | Key Operations |
|-------|-------------|----------------|
| **Checkout** | Get source code from Git | `checkout scm` |
| **Build Test Image** | Create Docker image with tests | `docker build`, `docker push` |
| **Deploy to Kubernetes** | Set up Selenium Grid in K8s | `kubectl apply` for Hub, Nodes |
| **Run Tests** | Execute test suite | `kubectl apply` test job, wait for completion |
| **Collect Results** | Retrieve and publish reports | `kubectl cp`, `publishHTML`, `archiveArtifacts` |
| **Cleanup** | Free up cluster resources | Delete job, scale down nodes |

---

### Jenkins Pipeline Stages

```groovy
pipeline {
    agent any
    
    environment {
        DOCKER_REGISTRY = 'your-registry.com'  // or 'docker.io' for Docker Hub
        IMAGE_NAME = 'selenium-test-runner'
        K8S_NAMESPACE = 'selenium-testing'
        DOCKER_CREDENTIALS = 'docker-registry-creds'  // Jenkins credential ID
    }
    
    stages {
        // 1. Checkout code from Git
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        
        // 2. Build test Docker image
        stage('Build Test Image') {
            steps {
                script {
                    docker.withRegistry('https://index.docker.io/v1/', env.DOCKER_CREDENTIALS) {
                        def imageTag = "${DOCKER_REGISTRY}/${IMAGE_NAME}:${BUILD_NUMBER}"
                        def testImage = docker.build(imageTag, "-f docker/Dockerfile .")
                        testImage.push()
                        testImage.push('latest')
                        env.TEST_IMAGE = imageTag
                    }
                }
            }
        }
        
        // 3. Deploy Selenium Grid to K8s
        stage('Deploy to Kubernetes') {
            steps {
                script {
                    kubectl apply -f k8s/namespace.yaml
                    kubectl apply -f k8s/configmap.yaml
                    kubectl apply -f k8s/selenium-hub-deployment.yaml
                    kubectl apply -f k8s/chrome-node-deployment.yaml
                    // Wait for grid to be ready
                    kubectl wait --for=condition=ready pod -l app=selenium-hub --timeout=120s
                }
            }
        }
        
        // 4. Run tests
        stage('Run Tests') {
            steps {
                script {
                    // Update image in job yaml
                    sed -i "s|your-registry/selenium-test-runner:latest|${env.TEST_IMAGE}|g" k8s/test-runner-job.yaml
                    
                    kubectl apply -f k8s/test-runner-job.yaml
                    kubectl wait --for=condition=complete job/selenium-test-runner --timeout=600s
                }
            }
        }
        
        // 5. Collect and publish reports
        stage('Collect Results') {
            steps {
                script {
                    // Copy reports from pod
                    kubectl cp <pod-name>:/app/reports ./test-reports
                    
                    // Publish HTML report in Jenkins
                    publishHTML([
                        reportDir: 'test-reports',
                        reportFiles: 'report.html',
                        reportName: 'Selenium Test Report'
                    ])
                    
                    // Archive artifacts
                    archiveArtifacts artifacts: 'test-reports/**/*'
                }
            }
        }
        
        // 6. Cleanup resources
        stage('Cleanup') {
            steps {
                script {
                    kubectl delete job selenium-test-runner
                    kubectl scale deployment selenium-node-chrome --replicas=0
                    kubectl scale deployment selenium-node-firefox --replicas=0
                }
            }
        }
    }
    
    post {
        always {
            cleanWs()  // Clean workspace
        }
        failure {
            // Send notification on failure
            emailext to: 'team@example.com', subject: 'Test Failed', body: 'Check Jenkins for details'
        }
    }
}
```

### Jenkins Setup Steps

1. **Install Plugins**:
   - Pipeline
   - Kubernetes CLI
   - HTML Publisher
   - Allure Jenkins Plugin (optional)

2. **Configure Credentials**:
   - Docker registry credentials
   - Kubernetes kubeconfig

3. **Create Pipeline Job**:
   - Point to Git repository
   - Use Jenkinsfile from repository

4. **Trigger Pipeline**:
   - Manual run
   - Webhook from Git (on push/PR)

### Viewing Reports in Jenkins

After pipeline completion:
1. Go to Jenkins job
2. Click on build number
3. Click "Selenium Test Report" tab
4. View HTML report with screenshots

---

## 📈 Scaling

### Scale Chrome Nodes

```bash
# Scale to 5 instances
kubectl scale deployment selenium-node-chrome --replicas=5 -n selenium-testing

# Verify scaling
kubectl get pods -n selenium-testing -l app=selenium-node-chrome
```

### Scale Firefox Nodes

```bash
# Scale to 3 instances
kubectl scale deployment selenium-node-firefox --replicas=3 -n selenium-testing
```

### Test Parallelization

Modify `test-runner-job.yaml`:

```yaml
args:
  - |
    pytest tests/ \
      -v \
      --html="$REPORT_FILE" \
      -n 4  # 4 parallel processes
```

**Optimal Configuration**:
- Number of test nodes × Max sessions = Parallel test capacity
- Example: 5 Chrome nodes × 2 sessions = 10 parallel tests

---

## 🔍 Troubleshooting

### Pod Not Starting

```bash
# Check pod events
kubectl describe pod <pod-name> -n selenium-testing

# Check logs
kubectl logs <pod-name> -n selenium-testing
```

### Common Issues

| Issue | Solution |
|-------|----------|
| `ImagePullBackOff` | Check Docker registry credentials |
| `CrashLoopBackOff` | Check resource limits, increase memory |
| `Connection refused` | Verify Selenium Hub service is running |
| `Test timeout` | Increase `SE_NODE_SESSION_TIMEOUT` in configmap |

### Debugging Tests

```bash
# Run test job with debug enabled
kubectl delete job selenium-test-runner -n selenium-testing
kubectl apply -f k8s/test-runner-job.yaml

# Stream logs
kubectl logs -f job/selenium-test-runner -n selenium-testing

# Exec into pod (if needed)
kubectl exec -it <pod-name> -n selenium-testing -- sh
```

### Deleting Resources

```bash
# Delete specific resources
kubectl delete -f k8s/test-runner-job.yaml

# Delete entire namespace (fastest option)
kubectl delete namespace selenium-testing
```

---

## 🛡️ Best Practices

### Security

✅ **Never commit secrets** - Use Kubernetes Secrets for sensitive data  
✅ **Use private registries** - Push images to private Docker registries  
✅ **RBAC enforcement** - Apply least-privilege access controls  
✅ **Network policies** - Restrict pod-to-pod communication  

### Performance

✅ **Resource limits** - Always set CPU/memory limits in deployments  
✅ **Image optimization** - Use slim bases (python:3.11-slim)  
✅ **Cleanup jobs** - Delete test resources after execution  
✅ **Parallel testing** - Use pytest-xdist for faster runs  

### Reliability

✅ **Health checks** - Configure liveness/readiness probes  
✅ **Retry logic** - Set appropriate backoff limits  
✅ **Persistent storage** - Use PVC for reports and artifacts  
✅ **Monitoring** - Integrate with Prometheus/Grafana  

### CI/CD

✅ **Immutable tags** - Use build numbers or Git hashes  
✅ **Staged deployments** - Test in dev before production  
✅ **Automated cleanup** - Always clean up test resources  
✅ **Report publishing** - Archive all test artifacts  

---

## 📚 Additional Resources

### Documentation

- [Selenium Grid Documentation](https://www.selenium.dev/documentation/grid/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [pytest Documentation](https://docs.pytest.org/)

### Test Suite Summary

| File | Marker Coverage | Test Cases |
|------|----------------|------------|
| `test_login.py` | smoke, regression, sanity, negative | TC-L01 Valid login · TC-L02 Invalid username · TC-L03 Invalid password · TC-L04 Logout · TC-L05 Page title · TC-L06 Empty credentials |
| `test_checkout.py` | smoke, regression, sanity, negative | TC-C01 Add single item · TC-C02 Add multiple items · TC-C03 Full checkout flow · TC-C04 Cart item count · TC-C05 Locked-out user · TC-C06 URL after login |
| `test_dashboard.py` | smoke, regression, sanity | TC-D01 Dashboard title · TC-D02 Products listed · TC-D03 Sort low→high · TC-D04 Sort high→low · TC-D05 Sort A→Z · TC-D06 Dashboard logout |

### Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

