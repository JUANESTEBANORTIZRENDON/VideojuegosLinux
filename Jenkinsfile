pipeline {
  agent any
  stages {
    stage('Build') {
      steps {
        script {
          sh 'docker build -t videojuegos_app:latest .'
        }
      }
    }
    stage('Test') {
      steps {
        script {
          sh 'python -m pip install -r requirements.txt'
          sh 'python -m pytest -q'
        }
      }
    }
    // Push stage is left as an exercise; configure credentials and registry
  }
}
