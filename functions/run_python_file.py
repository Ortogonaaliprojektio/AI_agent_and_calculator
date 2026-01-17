import os
import subprocess
def run_python_file(working_directory, file_path, args=None):
    if file_path.split(".")[-1]!="py": return f'Error: "{file_path}" is not a Python file'
    try:
        working_dir_abs=os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir: return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir): return f'Error: "{file_path}" does not exist or is not a regular file'
        command = ["python", target_dir]
        if args!=None: command.extend(args)
        subprocess_completion=subprocess.run(command,text=True,timeout=30,capture_output=True)
        process_output="Process exited with code X \n" if subprocess_completion.returncode!=0 else ""
        if subprocess_completion.stderr==None and subprocess_completion.stdout==None: process_output+="No output produced \n"
        if subprocess_completion.stderr!=None: process_output+="STDERR:"+subprocess_completion.stderr+"\n"
        if subprocess_completion.stdout!=None: process_output+="STDOUT:"+subprocess_completion.stdout+"\n"
        return process_output

    except Exception as e:
        return f"Error: executing Python file: {e}"