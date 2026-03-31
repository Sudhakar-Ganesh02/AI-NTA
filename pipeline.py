from core.capture import start_capture
from core.feature import extract
from core.preprocess import preprocess_data
from core.flow import create_flows
from core.detect import detect
from core.explain import explain_anomalies

def run_pipeline(progress=None):

    print("STEP 1: Capture")
    start_capture()

    print("STEP 2: Extract")
    extract()

    print("STEP 3: Preprocess")
    preprocess_data()

    print("STEP 4: Flow")
    create_flows()

    print("STEP 5: Detect")
    detect()

    print("STEP 6: Explain")
    explain_anomalies()

    return "Done"


# ✅ THIS WAS MISSING
if __name__ == "__main__":
    print("🚀 Starting Pipeline...")
    result = run_pipeline()
    print("✅ Pipeline Result:", result)