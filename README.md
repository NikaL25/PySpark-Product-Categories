# PySpark Product Categories Example

This project demonstrates how to use PySpark to join products with categories and find products without categories.

## Prerequisites

- Python 3.7 or higher installed and added to your PATH.
- Java Development Kit (JDK) 17 installed.
- `JAVA_HOME` environment variable set to your JDK 17 installation path (e.g., `C:\Program Files\Java\jdk-17`).
- Make sure `%JAVA_HOME%\bin` is added to your system PATH.
- (Optional) Download `winutils.exe` if you want to avoid warnings on Windows and set `HADOOP_HOME` accordingly.

## Setup

1. Clone the repository and navigate into it:

   ```bash
   git clone https://github.com/NikaL25/PySpark-Product-Categories.git
   cd PySpark-Product-Categories

   ```

2. Open a terminal (PowerShell or CMD) in the project directory.

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment:

venv\scripts\activate

On PowerShell:

.\venv\Scripts\Activate.ps1

On CMD:

.\venv\Scripts\activate.bat

5. Install PySpark:

pip install pyspark==3.3.2

6. Install the required dependencies:

pip install -r requirements.txt

## Running the Project

Run the main script with:

python run.py

## You should see output showing products matched with categories and products without categories.

📦 Product - Category pairs:
+------------+-------------+
|product_name|category_name|
+------------+-------------+
|Milk |Dairy |
|Bread |Bakery |
|Apples |Fruits |
|Apples |Bakery |
+------------+-------------+

🚫 Products without category:
+------------+
|product_name|
+------------+
|Tea |
+------------+

## Troubleshooting

If you see errors related to the Java gateway or version mismatch:

Verify your JAVA_HOME points to JDK 17 or later.

Check your Java version by running java -version.

If you get 'cmd' is not recognized errors:

Ensure C:\WINDOWS\System32 is in your system PATH.
