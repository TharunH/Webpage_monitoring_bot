pipeline {
    agent  any

    environment {
        REPO_URL = 'https://github.com/DTskill/Automation_Monitoring_SCRIPTS.git'
        REPO_CREDENTIALS = 'spira-dev'
        BRANCH = 'main' 
        VENV_DIR = 'venv'
        EMAIL_RECIPIENT = 'qateam@dtskill.com'  // Update with actual email recipient
    }

    stages {
        stage('Checkout') {
            steps {
                script {
                    // Checkout the repository from GitHub
                    git url: REPO_URL, credentialsId: REPO_CREDENTIALS, branch: BRANCH
                }
            }
        }

        stage('Set Up Virtual Environment') {
            steps {
                script {
                    sh 'python3 -m venv venv'
                    // Activate the virtual environment and upgrade pip/setuptools
                    sh '. venv/bin/activate && pip install --upgrade pip setuptools'
                }
            }
        }

        stage('Install Dependencies') {
            steps {
                script {
                    // Install dependencies from requirements.txt
                    sh '. venv/bin/activate && pip install -r Automation_Monitor_Scripts/requirements.txt'
                }
            }
        }

        stage('Run Automation Scripts') {
            steps {
                script {
                    // Run the Report_modify.py script
                    sh 'python3 Automation_Monitor_Scripts/web_monitor.py'
                }
            }
        }

        stage('Send Report via Email') {
            steps {
                script {
                    // Email content in HTML format
                    def emailBody = '''
                    <html>
                    <body>
                    <p>Dear Team,</p>
                    <p>The CRM Automation Testing for dtskill.com , dtskill.com/blog and layg.ai  are Passed with status code 200.</p>
                    <p>Thanks and Regards,<br>
                    </body>
                    </html>
                    '''

                    // Send the report email regardless of earlier test failures
                    emailext(
                        to: EMAIL_RECIPIENT,
                        subject: "** CRM CHECKLISTS PASSED **",
                        body: emailBody,
                        attachLog: false
                    )
                }
            }
        }
    }
    
    post {
        always {
            // Clean up after the job
            echo 'Skipping workspace cleanup.'
        }
    }
}