# ghidra_scripts/ExportDisassembly.py
# @category GX6605S
# @runtime Jython

import os
from ghidra.app.decompiler import DecompInterface

def run():
    print("Starting export...")
    # Get the current program
    program = getCurrentProgram()
    
    # 1. Export Strings
    print("Exporting strings...")
    string_table = program.getListing().getDefinedData(True)
    with open("kernel_strings.txt", "w") as f:
        for data in string_table:
            if data.getValue() is not None:
                f.write(str(data.getAddress()) + " : " + str(data.getValue()) + "\n")
                
    # 2. Export Full Disassembly
    print("Exporting disassembly...")
    with open("disassembly.txt", "w") as f:
        instructions = program.getListing().getInstructions(True)
        for inst in instructions:
            f.write(str(inst.getAddress()) + " : " + str(inst) + "\n")
            
    print("Export complete!")

run()
