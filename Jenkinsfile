
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/pip install pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv/bin/pytest -v test_app.py
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    # Stop earlier application
                    if [ -f /tmp/jenkins-flask-5001.pid ]; then
                        kill $(cat /tmp/jenkins-flask-5001.pid) 2>/dev/null || true
                        rm -f /tmp/jenkins-flask-5001.pid
                    fi

                    mkdir -p /tmp/jenkins-app-data

                    export DATA_DIR=/tmp/jenkins-app-data
                    export JENKINS_NODE_COOKIE=dontKillMe

                    nohup .venv/bin/flask --app app run \
                        --host=0.0.0.0 --port=5001 \
                        > app.log 2>&1 &

                    echo $! > /tmp/jenkins-flask-5001.pid
                '''
            }
        }


        stage('Verify') {
            steps {
                sh '''
                    for i in $(seq 1 15)
                    do
                        if curl -fsS http://localhost:5001/
                    then
                        echo "Application is running successfully!"
                    break
                    fi

                    sleep 2
                    done

            echo "Application Response:"
            curl -fsS http://localhost:5001/

            echo $BUILD_NUMBER > version.txt
            echo "Build number: $(cat version.txt)"
        '''

        archiveArtifacts artifacts: 'app.py,test_app.py,Jenkinsfile,requirements.txt,version.txt'
                }
        }

    }
}

        
