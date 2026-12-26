
pipeline {
    agent any

    environment {
        APP_PORT = '5001'
        DATA_DIR = "${WORKSPACE}/data"
        VENV = "${WORKSPACE}/venv"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code checked out successfully'
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv "$VENV"
                    "$VENV/bin/pip" install --upgrade pip
                    "$VENV/bin/pip" install -r requirements.txt pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    "$VENV/bin/pytest" -v test_app.py
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    mkdir -p "$DATA_DIR"

                    # Stop the previous application if it is running
                    if [ -f "$WORKSPACE/flask.pid" ]; then
                        OLD_PID=$(cat "$WORKSPACE/flask.pid")
                        kill "$OLD_PID" 2>/dev/null || true
                        rm -f "$WORKSPACE/flask.pid"
                    fi

                    # Start Flask in the background
                    export DATA_DIR="$DATA_DIR"
                    export JENKINS_NODE_COOKIE=dontKillMe

                    nohup "$VENV/bin/flask" --app app run \
                        --host=0.0.0.0 \
                        --port="$APP_PORT" \
                        > "$WORKSPACE/flask.log" 2>&1 &

                    echo $! > "$WORKSPACE/flask.pid"

                    echo "Flask application started on port $APP_PORT"
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    # Wait for Flask to become available
                    for i in $(seq 1 15); do
                        if curl -fsS http://localhost:$APP_PORT/; then
                            break
                        fi
                        sleep 2
                    done

                    # Verify the application response
                    curl -fsS http://localhost:$APP_PORT/ -o response.json

                    cat response.json

                    # Save the build number
                    echo "$BUILD_NUMBER" > version.txt
                '''

                archiveArtifacts artifacts: 'app.py,test_app.py,requirements.txt,Jenkinsfile,version.txt,response.json',
                                 fingerprint: true
            }
        }
    }
}
