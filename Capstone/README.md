\# Week 9 – Day Five: Telemetry Data Capstone



\## Project Overview



This project demonstrates the application of Python programming concepts to a practical oil and gas telemetry data processing task.



The Capstone processes raw well telemetry records, validates incoming data, converts pressure and temperature measurements into standard units, separates valid records from rejected records, and generates summary statistics for individual wells.



\## Project Structure



```text

Capstone/

├── README.md

├── data/

│   ├── cleaned\_telemetry.csv

│   ├── rejected\_records.csv

│   └── well\_summary.csv

├── src/

│   └── telemetry\_capstone.py

└── tests/

&#x20;   └── test\_telemetry\_capstone.py

```



\## Key Features



\- \*\*Pressure conversion:\*\* Converts PSI to kilopascals (kPa).

\- \*\*Temperature conversion:\*\* Converts Fahrenheit to Celsius.

\- \*\*Data validation:\*\* Identifies malformed records, invalid numeric values, and unsupported measurement units.

\- \*\*Data cleaning:\*\* Separates accepted telemetry records from rejected records.

\- \*\*Well performance summary:\*\* Calculates average pressure for active well records.

\- \*\*CSV export:\*\* Saves cleaned records, rejected records, and well summaries into separate CSV files.



\## Technologies Used



\- Python 3

\- CSV module

\- pathlib module

\- unittest framework



\## Generated Outputs



The project generates three CSV files:



| Output file | Description |

|---|---|

| `cleaned\_telemetry.csv` | Validated and normalized telemetry records. |

| `rejected\_records.csv` | Invalid records with their source line numbers and rejection reasons. |

| `well\_summary.csv` | Average pressure readings grouped by well ID for active records. |



\## Running the Project



From the repository root, run:



```bash

python Capstone/src/telemetry\_capstone.py

```



Provide the input file path and output directory when prompted.



\## Running the Tests



Execute the following command from the repository root:



```bash

python -m unittest discover -s Capstone/tests -v

```



The existing unit tests verify known pressure and temperature conversion values.



\## Learning Outcomes



Through this Capstone, I strengthened my understanding of:



\- Python functions and modular programming.

\- Exception handling and input validation.

\- Reading and writing CSV files.

\- Data transformation and normalization.

\- Grouping and summarizing records.

\- Unit testing and debugging.

\- Applying Python to practical oil and gas data challenges.



\---



\*\*Course:\*\* Charlotte Data Analytics \& Machine Learning Training  

\*\*Module:\*\* Python Programming – Week 9  

\*\*Class:\*\* Day Five – Capstone Project

