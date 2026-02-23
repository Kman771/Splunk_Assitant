import json
import random
from datetime import datetime, timedelta

# Number of entries
num_logs = 200  # change to 500 if needed

# Sample data for logs
components = ["MemoryController", "FirmwareLoader", "ATEComm", "APIService", "SensorMonitor", "ThermalSensor"]
error_types = ["ERROR", "WARNING", "FATAL"]
modules = ["CACHE_L1", "CACHE_L2", "CORE", "IO_PORT", "NETWORK"]
test_cases = [f"TC-{i}" for i in range(1, 31)]
benches = [f"TB-{i}" for i in range(1, 11)]

def random_time():
    base = datetime(2026, 2, 22, 8, 0, 0)
    return (base + timedelta(seconds=random.randint(0, 3600))).strftime("%Y-%m-%d %H:%M:%S")

def generate_entry():
    component = random.choice(components)
    error_type = random.choice(error_types)
    module = random.choice(modules)
    test_case = random.choice(test_cases)
    bench = random.choice(benches)
    timestamp = random_time()
    
    # Input: error message
    error_message = f"[{timestamp}] {error_type}: {component}: Issue occurred in module {module} on test bench {bench} during test case {test_case}"
    
    # Output: suspected error, action, time saved
    suspected_error = f"{module} may have encountered a fault or high load during {test_case} on {bench}, possibly due to resource limits or configuration issues."
    suggested_action = f"Inspect {module} and test bench {bench}, check for resource usage or configuration errors, and retry the test case {test_case}."
    estimated_time_saved = f"{random.randint(10, 30)} min"
    
    output_text = f"Suspected Error: {suspected_error}\nSuggested Action: {suggested_action}\nEstimated Time Saved: {estimated_time_saved}"
    
    return {
        "input": error_message,
        "output": output_text
    }

# Generate dataset
dataset = [generate_entry() for _ in range(num_logs)]

# Save as JSON
with open("illinois_instruments_finetune.json", "w") as f:
    json.dump(dataset, f, indent=2)

print(f"Generated {num_logs} entries in illinois_instruments_finetune.json")