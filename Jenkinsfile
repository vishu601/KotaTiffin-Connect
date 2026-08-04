pipeline {
  agent any

  environment {
    PIP_DISABLE_PIP_VERSION_CHECK = '1'
    VIRTUAL_ENV = '.venv'
    PATH = "${env.WORKSPACE}/${env.VIRTUAL_ENV}/bin:${env.PATH}"
    // Yahan apni Render ki Deploy Hook URL daal dena (jo Render dashboard se milegi)
    RENDER_DEPLOY_HOOK_URL = 'YAHAN_APNA_RENDER_DEPLOY_HOOK_URL_PASTE_KAR_DENA'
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
        docker compose down || true
        docker compose up --build -d
        '''
      }
    }

    stage('Deploy to Render via Webhook') {
      steps {
        sh '''#!/bin/sh
        if [ "$RENDER_DEPLOY_HOOK_URL" = "https://api.render.com/deploy/srv-d9onv3jm8hqs739gssh0?key=1yPk_BHswIY" ]; then
          echo "Render Deploy Hook URL is not set. Skipping deployment."
          exit 0
        fi

        echo "Triggering Render deployment..."
        curl -X POST "$RENDER_DEPLOY_HOOK_URL"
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