import os
import shutil
import subprocess
import sys


PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
ALLURE_RESULT = "report"
ALLURE_REPORT = "allure-report"


def main():
    print("========== Run pytest ==========", flush=True)
    result = subprocess.run([sys.executable, "-m", "pytest", *sys.argv[1:]], cwd=PROJECT_DIR)

    if not shutil.which("allure"):
        print("未检测到 allure 命令，已保留 report 原始结果。")
        sys.exit(result.returncode)

    print("========== Generate Allure HTML Report ==========", flush=True)
    report_cmd = ["allure", "generate", ALLURE_RESULT, "-o", ALLURE_REPORT, "--clean"]
    report_result = subprocess.run(report_cmd, cwd=PROJECT_DIR, shell=True)
    sys.exit(result.returncode or report_result.returncode)


if __name__ == "__main__":
    main()
