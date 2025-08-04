import subprocess
import json
import tempfile
import os

#function where gives script to run safely in jail
def execute_script_safely(script_content):
    """Execute Python script and separate main() return from stdout"""
    try:
        wrapped_script = f'''
import json
import sys

{script_content}

if __name__ == "__main__":
    try:
        result = main()
        print("__MAIN_RESULT__" + json.dumps(result), file=sys.stderr)
    except Exception as e:
        print("__MAIN_ERROR__" + str(e), file=sys.stderr)
'''
        
        script_path = '/tmp/user_script.py'
        with open(script_path, 'w') as f:
            f.write(wrapped_script)
        
        # Use Python directly with timeout for safety
        result = subprocess.run(
            ['python3', script_path],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        os.unlink(script_path)
        
        main_result = None
        main_error = None
        
        for line in result.stderr.split('\n'):
            if line.startswith('__MAIN_RESULT__'):
                try:
                    main_result = json.loads(line[15:])
                except:
                    main_error = "main() did not return valid JSON"
            elif line.startswith('__MAIN_ERROR__'):
                main_error = line[14:]
        
        return {
            'result': main_result,
            'stdout': result.stdout,
            'error': main_error
        }
        
    except Exception as e:
        return {
            'result': None,
            'stdout': '',
            'error': f'Execution error: {str(e)}'
        }




        
# Create temp file for script 
        # script_path = '/tmp/user_script.py'
        # with open(script_path, 'w') as f:
        #     f.write(wrapped_script)
        
        # # nsjail command to run the script safely
        # nsjail_cmd = [
        #     'nsjail',
        #     '-Mo',                        # One-shot mode
        #     '--disable_clone_newnet',     # Disable network namespace
        #     '--disable_clone_newuser',    # Disable user namespace  
        #     '--disable_clone_newpid',     # Disable PID namespace
        #     '--disable_clone_newns',      # Disable mount namespace (NEW!)
        #     '--disable_clone_newipc',     # Disable IPC namespace (NEW!)
        #     '--disable_clone_newuts',     # Disable UTS namespace (NEW!)
        #     '--disable_clone_newcgroup',  # Disable cgroup namespace (NEW!)
        #     '--chroot', '/tmp',           # Still restrict filesystem 
        #     '-R', '/usr',                 # Read-only access to /usr
        #     '-R', '/lib',                 # Read-only access to /lib
        #     '-R', '/lib64',               # Read-only access to /lib64
        #     '-T', '10',                   # 10 second timeout
        #     '--',
        #     'python3', '/tmp/user_script.py'

#         nsjail_cmd = [
#             'nsjail',
#             '-Mo',
#             '--chroot', '/tmp',       # jail root
#             '-R', '/usr',             # bind mount /usr to /usr inside jail (read-only)
#             '-R', '/lib',             # bind mount /lib        
#             '-R', '/bin',             # mount /bin (for basic commands)
#             '-R', '/etc',             # mount /etc (for config files)
#             '-T', '10',               # 10 second timeout
#             '--',
#             '/usr/local/bin/python3', '/user_script.py' # full path in xsjail
# ]

        
       