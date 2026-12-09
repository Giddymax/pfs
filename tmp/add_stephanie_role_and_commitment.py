from pathlib import Path
# Add proposed pilot role and commitment to Stephanie's CV, clearly separated from past employment.
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\build_stephanie_amekudzi_cv.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace("section_head('Volunteer experience and projects');p=D.add_paragraph(project);p.paragraph_format.space_after=Pt(0)\nD.core_properties.title", "section_head('Volunteer experience and projects');p=D.add_paragraph(project);p.paragraph_format.space_after=Pt(1)\nsection_head('Proposed Grainy Palace Farms pilot role');p=D.add_paragraph('Communications and Community Engagement Officer. Committed to the pilot; weekly time allocation to be confirmed.');p.paragraph_format.space_after=Pt(0)\nD.core_properties.title")
s=s.replace("Paragraph('VOLUNTEER EXPERIENCE AND PROJECTS',head_s),Paragraph(project,body_s)])", "Paragraph('VOLUNTEER EXPERIENCE AND PROJECTS',head_s),Paragraph(project,body_s),Paragraph('PROPOSED GRAINY PALACE FARMS PILOT ROLE',head_s),Paragraph('Communications and Community Engagement Officer. Committed to the pilot; weekly time allocation to be confirmed.',body_s)])")
if 'Proposed Grainy Palace Farms pilot role' not in s: raise RuntimeError('Role not added to docx builder')
if "PROPOSED GRAINY PALACE FARMS PILOT ROLE" not in s: raise RuntimeError('Role not added to PDF builder')
p.write_text(s,encoding='utf-8')

# Update concept note status and application worksheet.
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_maize_postharvest_concept.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace('Pilot availability to be confirmed; ongoing Youth Thinking and Behaviour Photography Project.','Committed to the pilot; weekly time allocation to be confirmed. Ongoing Youth Thinking and Behaviour Photography Project.')
p.write_text(s,encoding='utf-8')
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_application_intake_form.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace("('Stephanie Amekudzi’s pilot availability','Needs confirmation','Confirm time commitment and schedule for ongoing photography project')", "('Stephanie Amekudzi’s pilot commitment','Committed; hours to confirm','Confirm weekly time allocation and schedule for ongoing photography project')")
p.write_text(s,encoding='utf-8')
print('Updated role and commitment wording.')
