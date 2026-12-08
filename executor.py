import os
import shlex
import subprocess
import re
from contexttimer import Timer


def run_executable(executable, args, num_threads, num_runs=2):
    command = executable
    
    if args is not None:
        command += " " + (" ").join(list(args))

    print("Command: %s (%d threads)" % (command, num_threads))

    c = shlex.split(command)
    my_env = os.environ.copy()
    my_env['OMP_NUM_THREADS'] = str(num_threads)
    my_env['KMP_AFFINITY'] = 'scatter'
    
    
    timings = []
    for i in range(num_runs):
        p = subprocess.run(c, capture_output=True, text=True, env=my_env)
        
        if(p.returncode):
            print(p.stdout)
            print(p.stderr)
            return None
        

        match = re.search(r'TOTAL TIME TAKEN:\s*([0-9.eE+-]+)', p.stdout)
        if match:
            stencil_time = float(match.group(1))
            timings.append(stencil_time)
        else:
            print("TIME TAKEN not found in output.")
            return None
 
        
    
    return min(timings)




def run_command(command, cwd, shell=False, output_file=None):
    print("Executing command `%s`"%command)
    if command is None:
        return
    c = shlex.split(command)
    p = subprocess.run(c, cwd=cwd, shell=shell, capture_output=True)

    if output_file is not None:
        with open(output_file, 'w') as file:
            file.write(command)
            file.write("\n")
            file.write(p.stdout.decode('utf-8'))
            file.write("\n")
            file.write(p.stderr.decode('utf-8'))
    return p