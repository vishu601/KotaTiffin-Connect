pipeline {
  agent any

  environment {
    PIP_DISABLE_PIP_VERSION_CHECK = '1'
    VIRTUAL_ENV = '.venv'
    PATH = "${env.WORKSPACE}/${env.VIRTUAL_ENV}/bin:${env.PATH}"
    RENDER_API_KEY = credentials('render-api-key')
    RENDER_SERVICE_ID = credentials('render-service-id')
  }

  stages {
    stage('Checkout Code') {
      steps {
        git branch: 'main', url: 'https://github.com/vishu601/KotaTiffin-Connect.git'
      }
    }
    
    stage('Setup Python & Run Tests') {
      steps {
        sh '''#!/bin/sh
        python3 -m venv .venv
        . .venv/bin/activate
        pip install --upgrade pip
        pip install -r requirements.txt
        python manage.py test
        '''
      }
    }

    stage('Build & Deploy with Docker') {
      steps {
        sh '''#!/bin/sh
        docker compose down
        docker compose up --build -d
        '''
      }
    }

    stage('Deploy to Render') {
      steps {
        sh '''#!/bin/sh
        if [ -z "$RENDER_API_KEY" ] || [ -z "$RENDER_SERVICE_ID" ]; then
          echo "Render credentials are not configured. Skipping deployment."
          exit 0
        fi

        curl -s -X POST \
          -H "Authorization: Bearer $RENDER_API_KEY" \
          -H "Content-Type: application/json" \
          -d '{"serviceId":"'"$RENDER_SERVICE_ID"'"}' \
          https://api.render.com/v1/services/$RENDER_SERVICE_ID/deploys
        '''
      }
    }
  }

  post {
    always {
      archiveArtifacts artifacts: '**/staticfiles/**, Dockerfile, requirements.txt', allowEmptyArchive: true
      cleanWs()
    }
  }
}