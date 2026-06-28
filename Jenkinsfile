pipeline {
    agent any

    environment {
        DOCKER_REGISTRY = 'your-registry.com'
        IMAGE_NAME = 'selenium-test-runner'
        K8S_NAMESPACE = 'selenium-testing'
        SELENIUM_HUB = 'selenium-hub'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Test Image') {
            steps {
                script {
                    def imageTag = "${DOCKER_REGISTRY}/${IMAGE_NAME}:${BUILD_NUMBER}"

                    bat """
                        docker build -t ${imageTag} -f docker/Dockerfile .
                        docker push ${imageTag}
                    """

                    env.TEST_IMAGE = imageTag
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                script {
                    // Update image in job yaml
                    bat """
                        powershell -Command "(Get-Content k8s/test-runner-job.yaml) -replace 'your-registry/selenium-test-runner:latest', '${env.TEST_IMAGE}' | Set-Content k8s/test-runner-job.yaml"
                    """

                    // Apply configurations
                    bat """
                        kubectl apply -f k8s/namespace.yaml
                        kubectl apply -f k8s/configmap.yaml
                        kubectl apply -f k8s/selenium-hub-deployment.yaml
                        kubectl apply -f k8s/selenium-hub-service.yaml
                        kubectl apply -f k8s/chrome-node-deployment.yaml
                        kubectl apply -f k8s/firefox-node-deployment.yaml
                    """

                    // Wait for hub
                    bat """
                        kubectl wait --for=condition=ready pod -l app=selenium-hub -n ${K8S_NAMESPACE} --timeout=120s
                    """
                }
            }
        }

        stage('Run Tests') {
            steps {
                script {
                    // Delete previous job if exists
                    bat """
                        kubectl delete job selenium-test-runner -n ${K8S_NAMESPACE} --ignore-not-found=true
                    """

                    // Apply test job
                    bat """
                        kubectl apply -f k8s/test-runner-job.yaml
                    """

                    // Wait for completion
                    bat """
                        kubectl wait --for=condition=complete job/selenium-test-runner -n ${K8S_NAMESPACE} --timeout=600s
                    """
                }
            }
        }

        stage('Collect Results') {
            steps {
                script {
                    // Get pod name
                    def podName = powershell(
                        script: "kubectl get pods -n ${K8S_NAMESPACE} -l app=test-runner -o jsonpath='{.items[0].metadata.name}'",
                        returnStdout: true
                    ).trim()

                    // Copy reports
                    bat """
                        kubectl cp ${podName}:/app/reports ./test-reports -n ${K8S_NAMESPACE}
                    """

                    // Publish HTML report
                    publishHTML([
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'test-reports',
                        reportFiles: 'report.html',
                        reportName: 'Selenium Test Report'
                    ])

                    // Archive artifacts
                    archiveArtifacts artifacts: 'test-reports/**/*', allowEmptyArchive: true
                }
            }
        }

        stage('Cleanup') {
            steps {
                script {
                    // Scale down nodes
                    bat """
                        kubectl scale deployment selenium-node-chrome --replicas=0 -n ${K8S_NAMESPACE}
                        kubectl scale deployment selenium-node-firefox --replicas=0 -n ${K8S_NAMESPACE}
                    """

                    // Delete test job
                    bat """
                        kubectl delete job selenium-test-runner -n ${K8S_NAMESPACE} --ignore-not-found=true
                    """
                }
            }
        }
    }

    post {
        always {
            // Clean up workspace
            cleanWs()
        }
        failure {
            // Get logs on failure
            bat """
                kubectl logs -l app=test-runner -n ${K8S_NAMESPACE} --tail=200 > test-logs.txt || true
            """
            archiveArtifacts artifacts: 'test-logs.txt', allowEmptyArchive: true
        }
    }
}
