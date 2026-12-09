from pathlib import Path
p=Path('tmp/quality-redesign/build_ffint.py'); s=p.read_text(encoding='utf-8')
s=s.replace("OUT=Path('output/pdf/GPF-Sweet-Potato-Quality-Standards-Redesigned.pdf')", "OUT=Path('output/pdf/FFINT-Enterprise-Sweet-Potato-Quality-Standard.pdf')")
s=s.replace("FFINT Enterprise purchases roots that are true to variety, firm, clean and free from serious damage, rot, live pests and contamination. These requirements combine the GPF supplier guidance with the product specifications in the offtake agreement.", "FFINT Enterprise purchases roots that are true to variety, firm, clean and free from serious damage, rot, live pests and contamination.")
s=s.replace("The offtake agreement specifies US No. 1 grade (or equivalent local agribusiness grading). Each root should meet both size ranges below.", "Grade: US No. 1 (or equivalent local agribusiness grading). Each root should meet both size ranges below.")
s=s.replace(" P('The GPF source guide uses a 13.5 cm reference sample; this buyer standard follows the 4–5 cm diameter and 8–12 cm length in the FFINT offtake agreement instead.','MicroX')", "")
s=s.replace("Rejected produce remains the producer’s property under the offtake agreement. The buyer may reject lots that fail the agreed specifications.", "Rejected produce remains the producer’s property. The buyer may reject lots that fail these specifications.")
p.write_text(s,encoding='utf-8')

p=Path('tmp/quality-redesign/build_cocoyam.py'); s=p.read_text(encoding='utf-8')
s=s.replace("meta_data=[[meta('Buyer','FFINT Enterprise'),meta('Product','White cocoyam corms and cormels')],[meta('Delivery and price','Confirm for each cocoyam order'),meta('Lot rejection rule','More than 5% defective units')]]", "meta_data=[[meta('Buyer','FFINT Enterprise'),meta('Product','White cocoyam corms and cormels')]]")
s=s.replace("This standard is for sound, mature white-fleshed cocoyam supplied to FFINT Enterprise. In West Africa, “cocoyam” can refer to either <i>Xanthosoma</i> or <i>Colocasia</i>. This guide assumes white-fleshed <i>Xanthosoma sagittifolium</i> (new cocoyam/tannia); confirm the crop type and cultivar for each supply arrangement.", "This standard sets receiving, handling and field-practice requirements for sound, mature white cocoyam supplied to FFINT Enterprise.")
s=s.replace("Harvest when the crop is mature: commonly about 9–12 months after planting for Xanthosoma. Yellowing, wilting and drying leaves are useful signs; timing varies by variety and growing conditions.", "Harvest when the crop is mature. Yellowing, wilting and drying leaves are useful maturity signs; timing varies by variety and growing conditions.")
s=s.replace("Keep harvested corms out of direct sun and move them to shade promptly. FAO guidance advises not exposing harvested Xanthosoma corms to sun for more than two hours.", "Keep harvested corms out of direct sun and move them to shade promptly. Avoid prolonged sun exposure.")
start=s.index("story += section('Practice references',[\n")
end=s.index("\ndoc=FFINTDoc",start)
s=s[:start]+s[end:]
p.write_text(s,encoding='utf-8')
