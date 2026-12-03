from format_helpers import format_file
def group(*items):
    return {'items':[{'p':([ids] if isinstance(ids,int) else ids),'lead':lead} for ids,lead in items]}

print(format_file('01 - From revolution to one-party rule 1917-24.html',[
 group((6,'Social ownership and the communist ideal'),(7,'The claim to lead the workers'),(8,'Competing socialist movements')),
 group((16,'Closing the elected alternative'),(17,'The end of cooperation'),(18,'Restricting effective opposition')),
 group((23,'A central territorial base'),(24,'Military organisation'),(25,'Resources and requisitioning'),(26,'Conditional support')),
 group((29,'The expansion of terror'),(30,'Direction from the leadership')),
 group((34,'State institutions'),(35,'Party institutions')),
 group((36,'Discipline after discussion'),(37,'Administration and appointments')),
 group((40,'Suppressing the Kronstadt challenge'),([41,42],'Restricting organised opposition within the party')),
 group((46,'Prestige and collective leadership'),(47,'Limits on local implementation'),(48,'Illness and the succession')),
],notes='Retained the opening social setting and the February/October story in prose, together with peace-to-civil-war transitions, postwar economic/political synthesis and the final judgement. Selected lists explain distinct socialist ideas, routes to one-party rule, reasons for Red survival, terror mechanisms, party/state institutions and limits on Lenin’s authority. The faction ban’s explanation and consequence stay in one developed point.'))

print(format_file('01 - Recall and reasoning.html',[
 group((5,''),(6,'')),
],existing_lists=['ol.check','ul.evidence-chain'],notes='Existing recall and evidence lists already provide developed points. Clarified the two analytical decisions before the essay plan as a list; kept all model introduction, evaluation, mini-judgements and weighted conclusion in prose.'))

print(format_file('Source questions - value and weight.html',[
 group((5,''),(6,''),(7,'')),
 group((13,''),(14,''),(15,'')),
 group((17,''),(18,''),(19,'')),
 group((21,''),(22,''),(23,'')),
 group((34,''),(35,''),(36,'')),
 group((39,''),(40,''),(41,'')),
 group((44,''),(45,'')),
],notes='Made the source reasoning connections and worked-plan analytical steps visible as developed lists. Kept each proposed paragraph’s claim and mini-judgement in prose. All complete source answers, the short model opening and weighted conclusion remain untouched prose. Value and weight explanations remain distinct; no generic reliability paragraph was added to value.'))
