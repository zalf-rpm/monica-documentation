# Running MONICA via Rundeck (ZALF MONICA Users)

## Overview

MONICA users at ZALF who need to perform computationally intensive or large-scale simulations can run MONICA on the HPC cluster.
To simplify cluster access and standardize simulation workflows, the [Model and Simulation Infrastructure](https://www.zalf.de/en/struktur/cdp/mas/Pages/default.aspx) working group provides a web-based interface called [**Rundeck**](https://www.rundeck.com/).

Rundeck acts as a frontend between the user and the HPC system. Instead of submitting jobs manually via the command line, users configure and start MONICA simulations through predefined Rundeck jobs. These jobs automatically:

- Set up the computing environment  
- Distribute simulation tasks  
- Execute simulations using a producer–consumer setup

!!! note "MONICA 4"
    The Rundeck jobs work the same way for MONICA 3 and MONICA 4: they start MONICA workers (the [`monica-zmq-server`](../advanced/monica_server.md)) behind proxies and run your producer and consumer scripts. Which MONICA runs is chosen with the **Version** field (step 9) - MONICA 4 can be selected there once the MAS team has installed it on the cluster.

    Your scripts don't need to change for MONICA 4: its workers accept the MONICA 3 requests (`Env`) your producer sends today and give the same results. New producers can send [format 2](../configuration/overview.md) requests instead ([producer-consumer pipeline](python_producer_consumer.md)).

---

## How to Run MONICA Using Rundeck

This section provides a step-by-step guide to starting a MONICA simulation on the HPC cluster using Rundeck.

### Step 1: Log in to Rundeck

![Rundeck Login Page](../../images/user_guide/rundeck_login.png)

1. Open the Rundeck web interface in your browser: [Rundeck Web Interface](https://mas-service.zalf.de/rundeck)

2. Log in using your HPC credentials:

    - Username  
    - Password + Yubikey (2-factor authentication)

3. Under **Projects**, select **HPC-Cluster**.

### Step 2: Navigate to the MONICA jobs

![Rundeck dashboard](../../images/user_guide/rundeck_dashboard.png)

1. In the left-hand menu, click **Jobs**.

2. Go to the **MONICA** job folder.

    ![MONICA job folder](../../images/user_guide/rundeck_job.png)

3.	You will see several MONICA-related jobs. The most relevant one for running your simulation is the job **Monica Project**.

### Step 3: Open the MONICA job

1. Click on Monica Project.

2. The job configuration form will open.

    ![Job configuration form, part 1](../../images/user_guide/rundeck_job_config_form1.png)

    ![Job configuration form, part 2](../../images/user_guide/rundeck_job_config_form2.png)

    ![Job configuration form, part 3](../../images/user_guide/rundeck_job_config_form3.png)

3. All parameters required to start the MONICA simulation are specified on this page.

### Step 4: Configure the project source

**Project Source Type**

- **git**: clone a repository for this run
    - If selected, provide the repository URL. Example: `https://github.com/zalf-rpm/monica_example.git`
- **folder**: use an existing folder on the cluster
    - If selected, provide an absolute path on BeeGFS

### Step 5: Specify producer and consumer scripts

**Producer**

- Path (relative to the project root) of the producer script. Example: `producer.py`

**Consumer**

- Path (relative to the project root) of the consumer script. Example: `consumer.py`

### Step 6:	Select simulation setups

**Sim setups file name**

- Name of the CSV file containing the simulation setup definitions: Example: `sim_setups.csv`

**run-setups**

- JSON array of setups IDs to run. Examples: `[1]` will run setup ID 1 and `[1,2,3]` will run setup IDs 1, 2, and 3. The value must not contain spaces.

### Step 7: Configure data paths

**Climate data**

- Specify the path to the climate directory on BeeGFS.
- If the climate path is already handled inside your producer script, this field does not need to be changed.

**Project Data**

- Specify the path to your project data directory on BeeGFS. 
- If the project data path is already handled inside your producer script, this field does not need to be changed.

### Step 8: Configure runtime parameters

**Timeout**

- Specify the expected runtime of your simulation. 
- You can either enter a value manually or select one from the dropdown menu.
- The job will be stopped when this time limit is reached, so make sure to choose a value that is long enough for your simulation to complete.

**Number Worker**

- Total number of MONICA worker processes 
- For large simulations, increase this value to distribute the workload.

**HighMem** 

- Set to true to run on high-memory nodes. 
- Set to false to use standard compute nodes.

**Additional Parameters**

- Use this field to pass extra command-line arguments to the producer and consumer scripts.
- Parameters are passed to the scripts after the standard Rundeck arguments.
- You can write them as key-value pairs or in any format that your Python scripts are able to parse.
- Make sure that your producer script is written to read these additional parameters.

**Consumer Memory**

Controls the memory allocated to the consumer script. The consumer usually needs more memory if it stores many simulation results in memory before writing them to files.

Available options:

- **`tiny`**: 8 GB RAM
- **`normal`**: 32 GB RAM
- **`high`**: 80 GB RAM
- **`veryhigh`**: 160 GB RAM

Use `tiny` if the consumer writes results directly to files. Use a larger option if the consumer aggregates large outputs, stores many grid cells, or keeps long time series in memory.

**Producer Memory**

Controls the memory allocated to the producer script.

- **`tiny`**: 8 GB RAM
- **`normal`**: 32 GB RAM
- **`high`**: 80 GB RAM
- **`veryhigh`**: 160 GB RAM

Use `tiny` for simple setup generation. Use `normal` or higher if the producer loads large spatial datasets or performs preprocessing before sending simulations.

**Proxy Memory**

Controls the memory allocated to the MONICA proxy process.

- **`tiny`**: 12 GB RAM
- **`normal`**: 16 GB RAM
- **`high`**: 32 GB RAM
- **`veryhigh`**: 80 GB RAM

For most jobs, `tiny` or `normal` is sufficient. Use `high` or `veryhigh` if the job produces large outputs or uses many workers.

### Step 9: Select MONICA and Python versions

**Version**

- Choose the MONICA version from the dropdown menu (MONICA 3 or, once installed, MONICA 4).
- It is strongly recommended to select a specific version to ensure reproducible results.

**Python**

- Select the Python environment used for the producer and consumer scripts from the dropdown menu. 
- It is recommended to select:  `python3.10_3`

### Step 10: Start the Job

- Review all parameters carefully. 
- Click **Run Job Now**. 
- Rundeck will start the job and redirect you to the execution output page.

### Step 11: Retrieve Simulations Results

Simulation outputs are written to: 
`/beegfs/rpm/projects/monica_user/<USER>/<DATE>_<JOB_EXEC_ID>_<DATE>_<JOB_NAME>/out/`

You can use tools such as WinSCP to access and download your simulation results from the HPC system.
