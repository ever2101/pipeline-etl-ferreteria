pipeline {
    agent any

    environment {
        // Con barras normales hacia la derecha jamás volverás a ver este error
        PYTHON_PATH = "C:/Users/user/AppData/Local/Python/bin/python.exe" 
    }

    stages {
        stage('1. Instalar Dependencias de Datos') {
            steps {
                echo "Instalando u optimizando Pandas y OpenPyXL..."
                bat "${PYTHON_PATH} -m pip install pandas openpyxl --upgrade"
            }
        }

        stage('2. Ejecutar Transformacion') {
            steps {
                echo "Lanzando script de procesamiento de datos..."
                bat "${PYTHON_PATH} C:/ProyectosETL/etl_limpieza.py"
            }
        }
    }
}