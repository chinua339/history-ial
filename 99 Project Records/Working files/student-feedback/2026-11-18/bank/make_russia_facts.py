from pathlib import Path
import json

work=Path(__file__).parent
directory=Path('C:/Users/chinu/.codex/visualizations/2026/11/18/01a1eee0-7b38-7db3-a321-fff77d2fc9e1')
source=(directory/'russia-hard-reasoning.html').read_text(encoding='utf-8')
questions=json.loads((work/'russia-years-facts.json').read_text(encoding='utf-8'))
assert len(questions)==24
assert all(len(q['o'])==4 and 0<=q['a']<4 for q in questions)
start=source.index('  const questions = [')
end=source.index('  const version = ',start)
updated=source[:start]+'  const questions = '+json.dumps(questions,ensure_ascii=False,indent=2)+';\n'+source[end:]
updated=updated.replace('russia-hard-reasoning','russia-years-facts').replace('rhr-','ryf-').replace('russia-reasoning-24-v1','russia-years-facts-24-v1').replace('Russia · causes, power and judgement','Russia · years and key facts')
output=directory/'russia-years-facts.html'
assert not output.exists()
output.write_text(updated,encoding='utf-8')
check=(work/'check_russia_quiz.py').read_text(encoding='utf-8')
check=check.replace('russia-hard-reasoning','russia-years-facts').replace('rhr-','ryf-').replace('russia-quiz-','russia-facts-quiz-')
check=check.replace("answers=[int(x) for x in re.findall(r',a:(\\d),e:',html)]", "answers=[q['a'] for q in json.loads((work/'russia-years-facts.json').read_text(encoding='utf-8'))]")
(work/'check_russia_facts_quiz.py').write_text(check,encoding='utf-8')
print(str(output))
