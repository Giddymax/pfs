from pathlib import Path
p=Path('tmp/quality-redesign/build_ffint.py')
s=p.read_text(encoding='utf-8')
s=s.replace('A lot with more than 10% total defects is rejected and returned to the farmer, under the GPF quality guide.','A lot with more than 5% total defects is rejected and returned to the farmer.')
s=s.replace("# Explicitly preserve the draft status of the unfilled rejection percentage.\nnotice=Table([[P('<b>Draft alignment item:</b> The offtake agreement still shows the rejection clause as “more than [e.g., 5%]”. The GPF guide sets rejection at more than 10% total defects. Confirm one final threshold in the signed agreement. This document retains the GPF 10% total-defect rule pending that confirmation.','CallX')]],colWidths=[A4[0]-34*mm])", "# The user confirmed the 5% total-defect rejection threshold.\nnotice=Table([[P('<b>Rejection rule:</b> Any lot with more than 5% total defects is rejected and returned to the farmer.','CallX')]],colWidths=[A4[0]-34*mm])")
p.write_text(s,encoding='utf-8')
