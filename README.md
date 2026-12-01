# Pet Catalog – DevOps Project

## Project Overview

Pet Catalog is a web application that allows users to add pets to a database and retrieve existing records, including each pet's name and type of animal. It can be used to maintain a pet inventory and is especially useful for clinics that serve a variety of animals, such as cats, dogs, horses and snakes.

This project uses Django and Python for the application, with Docker, GitHub Actions and Kubernetes to implement the DevOps pipeline. It also includes security scanning and monitoring using Bandit, Trivy, Prometheus and Grafana.

## Technologies Used

- **Django** – Web application framework.
- **Python** – Programming language used to build the application.
- **SQLite** – Lightweight database used to store pet data.
- **Docker** – Used to build images and create containers for the application.
- **GitHub Actions** – Used to automate tests, security scans and Docker image builds.
- **Kubernetes** – Used to manage and orchestrate containers.
- **Minikube** – Used to run Kubernetes locally.
- **Bandit** – Security tool used to identify potential vulnerabilities in the Python code.
- **Trivy** – Security tool used to scan Docker images for vulnerabilities.
- **Prometheus** – Used to collect metrics from the application.
- **Grafana** – Used to display metrics collected by Prometheus through dashboards.

## Pet Catalog Application Architecture

Follow the steps below to understand how the application moves from the source code to deployment and monitoring.

1. Store the source code in GitHub.

2. When changes are pushed to the main branch or a pull request is created, GitHub Actions automatically runs the configured workflow.

   The workflow includes the following steps:

   1. Install the required Python dependencies.
   2. Run unit tests using Pytest.
   3. Run Django migrations in the CI environment.
   4. Check if there are any missing database migrations.
   5. Run Bandit security scans across the Python code.
   6. Build a Docker image for scanning and check it for vulnerabilities using Trivy.
   7. Once all the required checks have passed, build and publish the Docker image to GitHub Container Registry.

3. Use GitHub Container Registry (GHCR) to store the published Docker images. Different tags allow you to identify and use specific application versions.

4. Create a GitHub Release to trigger the release workflow, which builds and publishes the versioned Docker image.

5. Download the published Docker image from GHCR and deploy it to Minikube. These deployment steps can be performed manually through the Visual Studio Code terminal.

6. Use Kubernetes to manage the application containers and provide persistent storage for the SQLite database through a PersistentVolumeClaim (PVC).

7. Use Prometheus to collect metrics from the application and Grafana to display the collected metrics through dashboards.

## Project Structure

The following folders and files contain the main application code and configuration:

- **api/** – Contains the files needed for the Django application, including models, views, serializers, URLs, migrations and unit tests.
- **petcatalog/** – Contains the main Django project configuration, including settings and URL configuration.
- **k8s/** – Contains the YAML files needed for the Kubernetes configuration, including the Deployment, Service and PersistentVolumeClaim.
- **monitoring/** – Contains the configuration files for Prometheus and Grafana.
- **data/** – Directory used as the mount point for the SQLite database persistent storage.
- **Dockerfile** – Contains the instructions used to build the Docker image.
- **pytest.ini** – Contains the configuration for running unit tests with Pytest.
- **requirements.txt** – Contains the Python dependencies needed by the application and its testing tools.
- **.github/workflows/** – Contains the GitHub Actions workflow used to automate testing, security scans and Docker image building.

## Running the Application Locally

Follow these steps to run the Django application on your local machine.

**1. Clone the repository:**

```bash
git clone https://github.com/CamilaPFaria/devops-course-task3-L00205475.git
```

**2. Navigate to the project directory:**

```bash
cd devops-course-task3-L00205475
```

**3. Create and activate a virtual environment:**

```bash
python -m venv .venv
source .venv/bin/activate
```

**4. Set the Django secret key for local development:**

Use a local development key. Do not commit the key to GitHub.

```bash
export DJANGO_SECRET_KEY="your-local-development-key"
```

**5. Install the required dependencies:**

```bash
pip install -r requirements.txt
```

**6. Apply the database migrations:**

```bash
python manage.py migrate
```

**7. Start the Django development server:**

```bash
python manage.py runserver
```

Access the API through your browser:

http://127.0.0.1:8000/api/pets/

## Automated Testing and CI/CD Pipeline

Use GitHub Actions to automate the tests, security scans and Docker image build.

The workflow configuration is stored in:

`.github/workflows/test.yaml`

When a pull request is created, changes are pushed to the main branch or a GitHub Release is published, GitHub Actions runs the workflow according to its configured triggers.

The workflow includes the following steps:

1. Install the required Python dependencies.
2. Run the unit tests using Pytest and generate the test and coverage reports.
3. Run Django migrations in the CI environment.
4. Check if there are any missing database migrations.
5. Run Bandit to identify potential security issues in the Python code.
6. Build a Docker image for scanning and use Trivy to check it for vulnerabilities.
7. Once all the required checks have passed, build and publish the Docker image to GitHub Container Registry (GHCR).

![alt text](image-2.png)

Use the published Docker image tags to identify different application versions and select the version needed for deployment.

GitHub Releases can also be used to trigger the release workflow and publish versioned Docker images.

## Deploying the Application to Kubernetes

Use Minikube to run Kubernetes locally and deploy the Pet Catalog application.

**1. Start Minikube:**

```bash
minikube start
```

**2. Download the published Docker image from GHCR.**

Replace the version in the example with the release you want to deploy.

```bash
docker pull ghcr.io/camilapfaria/devops-course-task3-l00205475:v1.0.2
```

**3. Load the image into Minikube.**

This makes the Docker image available to Kubernetes locally.

```bash
minikube image load ghcr.io/camilapfaria/devops-course-task3-l00205475:v1.0.2
```

**4. Update the image reference in `k8s/deployment.yaml`.**

Use the same image version that was downloaded and loaded into Minikube.

For example:

```yaml
image: ghcr.io/camilapfaria/devops-course-task3-l00205475:v1.0.2
imagePullPolicy: Never
```

The `Never` image pull policy tells Kubernetes to use the image already available in Minikube instead of trying to download it.

**5. Apply the Kubernetes Deployment:**

```bash
kubectl apply -f k8s/deployment.yaml
```

**6. Check that the rollout completes successfully:**

```bash
kubectl rollout status deployment/pet-catalog
```

**7. Check the running Pods:**

```bash
kubectl get pods
```

**8. Check the persistent storage:**

```bash
kubectl get pvc
```

Make sure the PersistentVolumeClaim shows the `Bound` status.

## Accessing the Django REST API

Use Kubernetes port forwarding to access the application from your local machine.

**1. Open a separate VS Code terminal and run:**

```bash
kubectl port-forward service/pet-catalog-service 8001:8000
```

Keep this terminal open while accessing the application.

**2. Open the API in your browser:**

http://127.0.0.1:8001/api/pets/

The API allows you to retrieve existing pet records and create new ones.

**3. Add a new pet using a POST request.**

Open another terminal and run:

```bash
curl -i -X POST http://127.0.0.1:8001/api/pets/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Jojo","species":"Turtle","age":3}'
```

Check that the API returns HTTP 201 Created, confirming that the new pet was successfully created.

**4. Retrieve the pet records using a GET request:**

```bash
curl http://127.0.0.1:8001/api/pets/
```

Check the response to confirm that the new pet appears with its name, species and age.

## Monitoring with Prometheus and Grafana

Use Prometheus to collect metrics from the Django application and Grafana to display the collected metrics through dashboards.

### Accessing Prometheus

**1. Open another VS Code terminal and run:**

```bash
kubectl port-forward service/prometheus-service 9090:9090
```

**2. Open the Prometheus interface in your browser:**

http://127.0.0.1:9090

Open the Targets section and check that the application target is being scraped successfully.

![alt text](image-1.png)

### Accessing Grafana

**1. Open another VS Code terminal and run:**

```bash
kubectl port-forward service/grafana-service 3000:3000
```

**2. Open Grafana in your browser:**

http://127.0.0.1:3000

Log in using the configured Grafana credentials.

Open the configured dashboard to view the metrics collected from the application.

Prometheus collects the metrics, while Grafana queries Prometheus and displays the information through dashboards.

![alt text](image.png)