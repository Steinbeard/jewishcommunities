"""Curated study-event prose. Reapply after catalog generation, not by overrides.

Existing localization keys and event IDs stay stable. Mechanics go in tooltips or
the completion widget; these strings describe the reader's experience.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
W = "#italic [ROOT.Char.Custom('KehillahStudyCurrentWorkName')]#!"
F = "#italic [ROOT.Char.Custom('KehillahStudyFinishedWorkName')]#!"

TEXT = {
    "kehillah_study_torah.0001.desc": "I set down my notes and consider what to read next.",
    "kehillah_study_fundamentals_opening_desc": "\\n\\nBefore following the arguments built upon these pages, I must make their words and central teachings familiar. This course will lay that foundation.",
    "kehillah_study_fundamentals_success_desc": f"I close {F} with its words and central teachings more firmly in mind. Passages I had known separately have begun to form a whole. The questions marked in my notes can now become the starting point of a closer reading.",
    "kehillah_study_fundamentals_failure_desc": f"I have worked through {F}, but cannot yet bring its many passages into a clear account. My notes show where I lost the thread. Another reading, or a better guide, may help me find it.",
    "kehillah_study_track_failure_desc": f"I return to the last pages of {F} with several questions still unanswered. The understanding I brought to this course remains, but I have not carried it as far as I hoped. I must decide whether to try again or prepare another way.",
    "kehillah_study_torah.0001.unmastered_desc": f"I put down {F} with its central argument still unsettled in my mind. I have found the places that trouble me; I have not yet found how they fit together.",
    "kehillah_study_torah.0001.repeat_mastered_desc": f"Returning to {F} has drawn my attention to passages I once hurried past. My notes are fuller now, and several old questions have better answers.",
    "kehillah_study_torah.0001.repeat_mastered_desc_2": f"I close {F} again. Familiar words have made room for distinctions I had overlooked, and I leave this reading with a surer grasp of the work.",
    "kehillah_study_torah.0001.repeat_unmastered_desc": f"This return to {F} has left the harder questions where they were. I still have what I learned before; for the next step, I may need a different approach.",
    "kehillah_study_torah.0001.depth_step_desc": f"My final notes on {F} answer questions I could only state at the beginning of this course. Following [ROOT.Char.Custom('KehillahDepthStepReading')], I have learned to hold more of its difficult passages together. There will be further questions, but this reading has taken me somewhere new.",
    "kehillah_study_torah.0001.how_chavruta": " [ROOT.Char.MakeScope.Var('kehillah_study_finished_partner').GetCharacter.GetTitledFirstName]'s questions have tested my account at every turn.",
    "kehillah_reading_choose_prompt": "\\n\\nThe text is familiar, but a closer reading may still yield something new. Which way of interpretation shall I follow?",
    "kehillah_reading_partner_ready": "\\nMy [kehillah_chavruta|E], [kehillah_study_chavrusa_candidate.GetTitledFirstName], takes a place across the table.",
    "kehillah_reading_no_open_reading": "\\n\\nI know the text's outline, but have yet to learn a way of pursuing it further. A teacher or a commentary may show me where to begin.",
    "kehillah_study_torah.0001.a": "Return to a familiar work.",
    "kehillah_study_torah.0001.retry": "Return to the questions I left unanswered.",
    "kehillah_study_torah.0001.later": "Put the books aside while I consider my next course.",
    "kehillah_study_torah.0001.later_tt": "End this course. Completed readings, depth and rewards are retained. Choose another course from the Beit Midrash when ready.",
    "kehillah_study_torah.0008.desc": "[ROOT.Char.Custom('KehillahStudyCurrentWorkName')] lies open beside my unfinished notes. Another work, [ROOT.Char.Custom('KehillahStudyPendingWorkName')], has caught my attention. Shall I leave the present course and begin it?",
    "kehillah_study_torah.0008.a_tt": "Begin a fresh course on the selected work. Unfinished course progress and its temporary insight are lost; completed readings and mastery depths are retained.",
    "kehillah_study_torah.0003.parshanut_or_talmudics_desc": "A passage from another work returns to me as I read. Set beside the page in front of me, it suggests a distinction I had missed. I can follow the connection myself, or ask another reader to test it.",
    "kehillah_study_torah.0003.hashkafa_desc": "An argument I met in another work of [kehillah_machshavah|E] bears on the page before me. The connection is promising, but I have not yet worked out whether it holds.",
    "kehillah_study_torah.0005.desc": "An earlier reader has written beside a difficult line: first a question, then an answer in another ink. I cannot identify the hand. The question, however, is one I have been asking myself.",
    "kehillah_study_torah.0006.desc": "The household is quiet and the lamp is low. I have almost brought the passage into order, but each answer leaves one more difficulty. I could work through the night, or trust a rested mind to find what I cannot see now.",
    "kehillah_study_torah.0007.desc": "[kehillah_study_child.GetFirstName] has been watching me read. A small finger comes to rest beside the passage. Why, the child asks, do the sages disagree over something so small? Explaining the question may force me to understand my own answer.",
    "kehillah_study_course.0001.desc": f"I have returned to the same passage of {W} for three evenings. Each account leaves one word unexplained. My notes stop at the same place, and the answer does not come merely because I read the line again.",
    "kehillah_study_course.0001.desc_mentor_read": "\\n\\n[kehillah_course_mentor.GetTitledFirstName] has studied this work and may know how the difficulty is answered.",
    "kehillah_study_course.0001.desc_mentor": "\\n\\n[kehillah_course_mentor.GetTitledFirstName] has read widely. Even without knowing this work, another reader may see what I have missed.",
    "kehillah_study_course.0002.desc": f"[kehillah_course_chavruta.GetTitledFirstName] and I have spent the afternoon arguing over three lines of {W}. Our [Glossary('machloket', 'KEHILLAH_GLOSS_MACHLOKET')] has reached the point where each of us can repeat the other's answer, yet neither will accept it. One of us must yield, or we must begin the argument again.",
    "kehillah_study_course.0002.desc_long": "\\n\\nWe have completed a course together before. I know [kehillah_course_chavruta.GetSheHe] usually has a reason for refusing to let a question go.",
    "kehillah_study_course.0002.desc_longer": "\\n\\nAfter [ROOT.Char.MakeScope.Var('kehillah_chavruta_courses').GetValue|0] courses together, I have learned to attend to the objections [kehillah_course_chavruta.GetSheHe] repeats most stubbornly.",
    "kehillah_study_course.0003.desc": f"The sentence in my copy of {W} breaks off where its meaning should become clear. A word may be missing, or a copyist may have joined two lines. Before I build an argument on this passage, I must decide what I trust the page to say.",
    "kehillah_study_course.0003.desc_sofer": "\\n\\n[kehillah_course_sofer.GetTitledFirstName], our [kehillah_sofer|E], could compare the page with another copy.",
    "kehillah_study_course.0004.desc_lord": f"[kehillah_course_lord.GetTitledFirstName] noticed {W} in my hands and asked what it teaches about [kehillah_course_lord.GetFaith.GetAdherentNamePlural]. I cannot forget that our community lives on [kehillah_course_lord.GetHerHis] land while I consider my answer.",
    "kehillah_study_course.0004.desc": f"At [kehillah_course_lord.GetTitledFirstName]'s court, [kehillah_course_guest.GetTitledFirstName] asked about {W}. The first question was courteous. The next was whether it says anything about [kehillah_course_guest.GetFaith.GetAdherentNamePlural].",
    "kehillah_study_course.0004.desc_end": "\\n\\nWhatever I say here may be repeated beyond this room.",
    "kehillah_study_course.0005.desc": f"I fell asleep over {W}. In my dream the letters gathered into a name I could not pronounce. Waking has returned me to the familiar page, but the shape of that name remains in my thoughts. I must decide what, if anything, to make of it.",
    "kehillah_study_course.0006.desc": f"I had marked a disagreement between {W} and our community's [Glossary('minhag', 'KEHILLAH_GLOSS_MINHAG')] for later consideration. This morning [kehillah_course_asker.GetTitledFirstName] brought me a case that turns on precisely that difference. The question now needs an answer someone can live by.",
    "kehillah_study_course.0007.desc": f"A word in {W} appears nowhere else in the passages I have compared. The meaning of the verse turns on it, yet the translations give me several possible answers. I must choose whether to defend one or leave the uncertainty visible.",
    "kehillah_study_course.0007.b": "Let the received translation guide this passage.",
    "kehillah_study_course.0008.desc": f"Reading a passage of {W} through [kehillah_reading_remez|E], I can follow its account of the soul and body. Yet I am less certain what remains of the story it tells on the surface. Must one reading displace the other?",
    "kehillah_study_course.0009.desc": f"I am preparing a sermon for [Glossary('Shabbat', 'KEHILLAH_GLOSS_SHABBAT')]. A passage in {W} joins a familiar verse to a question the congregation knows well. Before I take it to the synagogue, I must decide who should give it voice.",
    "kehillah_study_course.0010.desc": f"Two passages of {W} seem to rest on opposing assumptions. The work answers the difficulty briefly, but I cannot yet explain why that answer should satisfy me. If there is a distinction here, I must find it rather than merely repeat it.",
    "kehillah_study_course.0011.desc": f"I have begun reading {W} before the morning prayer. Its words return to me when I pray, slowing phrases I once hurried through. I must decide whether to make room for this practice among the other demands of my days.",
    "kehillah_study_course.0012.desc": f"The practices described in {W} ask more of a reader than explanation: fasting, immersion and the recitation of names. I have followed the argument on the page. Whether to undertake those preparations myself is another decision.",
    "kehillah_sheelah.0011.desc": "[kehillah_study_student.GetTitledFirstName] has sent me a [Glossary('she’elah', 'KEHILLAH_GLOSS_SHEELAH')] about [kehillah_study_student.Custom('KehillahStudyCurrentWorkName')]. Beside the copied passage are [kehillah_study_student.GetHerHis] attempts to explain it. The difficulty is carefully stated; I must decide how much of an answer I can give.",
    "kehillah_sheelah.0012.full": "[kehillah_study_teacher.GetTitledFirstName]'s letter takes my difficulty seriously. [kehillah_study_teacher.GetSheHe|U] follows the argument step by step, showing where my account went astray. I return to the book with a better guide, though the work of understanding it is still mine.",
    "kehillah_sheelah.0012.brief": "[kehillah_study_teacher.GetTitledFirstName] has sent a short answer. It does not settle every question, but it restores the thread I had lost. I can return to the next pages with a clearer sense of what to ask.",
    "kehillah_sheelah.0012.declined": "[kehillah_study_teacher.GetTitledFirstName] cannot answer the passage on the account I sent. I must explain the difficulty more clearly, seek another reader, or work through it myself.",
    "kehillah_sheelah.0012.moved_on": "[kehillah_study_teacher.GetTitledFirstName]'s reply has arrived after I put that work aside. I read the letter with interest, but it cannot carry forward the course now before me.",
    "kehillah_sheelah.0012.mastery_tt": "The reply advances this course and supplies an insight bonus to its success chance. It does not guarantee mastery of a profiled work or teach a new method by itself.",
    "kehillah_reading_read.0001.desc": "I have reached the end of #italic [GetPlayer.Custom('KehillahReadOfferWork')]#!. Its use of [GetPlayer.Custom('KehillahReadOfferReading')] has become familiar enough for me to try the method elsewhere. Whether to make its conclusions my own is a further question.",
    "kehillah_reading_read.0001.a": "I will put this way of reading to use.",
    "kehillah_reading_read.0001.b": "I have read it closely enough to frame my objections.",
    "kehillah_reading_read.0002.desc": "This course has given my studies a firmer foundation. I have not received [kehillah_semikha|E], nor answered every question in the work, but I can now take a place among those who devote themselves to learning. Will I make that devotion a larger part of my life?",
    "kehillah_reading_read.0003.desc": "In my studies under [kehillah_read_rebbe.GetTitledFirstName], I have repeatedly met [GetPlayer.Custom('KehillahTeachOfferReading')]. I can now explain what questions the method asks of a passage and how it tests an answer. I must decide what place to give it in my own studies.",
    "kehillah_depth.0001.desc": "My study of #italic [ROOT.Char.Custom('KehillahDepthPioneerWork')]#! through [ROOT.Char.Custom('KehillahDepthPioneerReading')] has carried me beyond the answers preserved by my rite's teachers. Their work helped me reach this point; the next account must be one I can defend myself.\\n\\nI could set it down for other readers, or first hear what questions my students would ask.",
    "kehillah_depth.0003.desc": "I taught [kehillah_depth_talmid.GetName] to study through [ROOT.Char.Custom('KehillahDepthSurpassedReading')]. Now [kehillah_depth_talmid.GetSheHe] has sent me an account of #italic [ROOT.Char.Custom('KehillahDepthSurpassedWork')]#! that goes beyond what I could teach. How shall I answer a student who has carried the work further?",
    "kehillah_review.0001.desc": "I have worked through #italic [GetPlayer.Custom('KehillahReviewWork')]#! and considered what it offers other readers. A [Glossary('haskamah', 'KEHILLAH_GLOSS_HASKAMAH')] would place my name behind the work. Am I ready to recommend it?",
    "kehillah_review.0001.a.tt": "Your approbation raises the work's [kehillah_book_standing|E] in your rite. It does not increase your own mastery depth; your Piety will respond to the work's subsequent reception.",
    "kehillah_minds.0001.desc": "The argument of #italic [GetPlayer.Custom('KehillahMindsWork')]#! has followed me beyond the page. It makes a case for [GetPlayer.Custom('KehillahMindsTenet')] that I can no longer dismiss without an answer. Whether it has persuaded me is another matter.",
    "kehillah_review.0010.desc": "#italic [GetPlayer.Custom('KehillahReviewWork')]#! defends conclusions I was taught to reject. I have begun to understand how its author reaches them. Now I must decide whether to continue, answer the argument, or act against the work itself.",
    "kehillah_learn_torah_journey.0001.desc": "[kehillah_journey_host.GetTitledFirstName] has opened the [kehillah_yeshiva|E]'s library to me. I can take up the work I came for, or look for another that would help answer the questions I brought.",
    "kehillah_learn_torah_journey.0001.desc.fallback": "I have been given a place among the readers of this library. Its shelves may hold a text, or a commentary, that my own library lacks. I should decide what I hope to learn before choosing a book.",
    "kehillah_learn_torah_journey.0002.desc": "[kehillah_journey_host.GetTitledFirstName]'s shelves hold works of [kehillah_parshanut|E]. Which would best serve the questions I have brought?",
    "kehillah_learn_torah_journey.0003.desc": "[kehillah_journey_host.GetTitledFirstName]'s shelves hold works of [kehillah_talmudics|E]. I can begin an unfamiliar work or prepare for a closer reading of one I know.",
    "kehillah_learn_torah_journey.0004.desc": "[kehillah_journey_host.GetTitledFirstName]'s shelves hold works of [kehillah_machshavah|E]. I should choose an argument worth examining, whether or not I expect to accept its conclusions.",
    "kehillah_learn_torah_journey.0005.desc": "There is more here than the work I came for. I can look for a useful commentary, widen my reading, or return to the book already chosen.",
    "kehillah_learn_torah_journey.0006.desc": "[kehillah_journey_host.GetName] has shown me the books kept at [kehillah_journey_destination_title.GetName]. Several are absent from my own shelves. A copy would let me return to their questions after this visit ends.",
    "kehillah_learn_torah_journey.0006.desc.fallback": "Several books on these shelves are absent from my own library. I could have a copy made to continue studying them at home.",
    "kehillah_learn_torah_journey.0010.desc": "A journey should begin with a question worth pursuing. I can seek an unfamiliar work or a commentary that will help me return to a difficult one. Where shall I go, and what shall I ask to read?",
    "kehillah_learn_torah_journey.0010.desc.none": "I have read the works these libraries presently offer. Further study may still lie in their interpretations, their teachers, or passages I have not yet understood.",
    "kehillah_learn_torah_journey.0033.desc": "Our course has drawn to a close. [kehillah_visit_new_rebbe.GetName] has considered the questions I brought and the answers I attempted, and now offers to take me as a student. The invitation reaches beyond this visit: shall I acknowledge [kehillah_visit_new_rebbe.GetHerHim] as my [kehillah_rebbe|E]?",
}

TEXT.update({
    "kehillah_study_course.0002.a": "Let me show where the text supports my answer.",
    "kehillah_study_course.0005.a": "I must set it down before the memory fades.",
    "kehillah_study_course.0005.b": "A day's fast and prayer will help me consider it.",
    "kehillah_study_course.0006.c": "I need time to weigh the text against our custom.",
    "kehillah_study_course.0009.a": "I will bring this teaching to the congregation.",
    "kehillah_study_course.0009.c": "I will keep this passage for my own study.",
    "kehillah_study_course.0011.b": "Let me ask [kehillah_course_spouse.GetTitledFirstName] to read it with me.",
    "kehillah_study_course.0011.c": "I will return to my usual hours of study.",
    "kehillah_study_course.0050.desc": "I am about to begin #italic [ROOT.Char.Custom('KehillahStudyCurrentWorkName')]#! without a study partner. A [kehillah_chavruta|E] could read with me, question each line, and challenge the answers I am too ready to accept. Whom should I ask?",
    "kehillah_study_course.0050.desc_1": "\\n\\n[kehillah_chavruta_c1.GetTitledFirstName] is the most learned reader in my household.",
    "kehillah_study_course.0050.desc_2": "\\n\\nThe most learned readers in my household are [kehillah_chavruta_c1.GetTitledFirstName] and [kehillah_chavruta_c2.GetTitledFirstName].",
    "kehillah_study_course.0050.desc_3": "\\n\\nI could ask [kehillah_chavruta_c1.GetTitledFirstName], [kehillah_chavruta_c2.GetTitledFirstName], or [kehillah_chavruta_c3.GetTitledFirstName], the most learned readers in my household.",
})

TEXT.update({
    "kehillah_learn_torah_journey.0030.desc_term": "After the first lecture, [kehillah_visit_teacher.GetTitledFirstName] introduces me to [kehillah_visit_fellow_1.GetTitledFirstName]. We are to read together and bring our teacher the questions we cannot settle between ourselves.",
    "kehillah_learn_torah_journey.0030.desc_teacher_only": "[kehillah_visit_teacher.GetTitledFirstName] will guide my study of [ROOT.Char.Custom('KehillahStudyCurrentWorkName')] during this stay. I have no partner for this course, but I can bring the teacher questions of my own.",
    "kehillah_learn_torah_journey.0030.desc_fellows_only": "I have found no teacher for this course, but the tables are full of readers. [kehillah_visit_fellow_1.GetTitledFirstName] makes room for me on the bench. We can begin by testing our accounts against one another.",
    "kehillah_learn_torah_journey.0030.desc_alone": "For now I have neither teacher nor partner for this course. I open [ROOT.Char.Custom('KehillahStudyCurrentWorkName')] and begin with the questions I can state for myself.",
    "kehillah_learn_torah_journey.0020.desc": "[kehillah_maskil_teacher.GetName] has heard my account of the verse and the objections I can answer. At the end of our discussion, [kehillah_maskil_teacher.GetSheHe] calls me maskil: someone ready to take a place among those who teach.",
    "kehillah_study_torah.parshanut.tanakh_torah_tt": "Before me lie the laws and narratives of [kehillah_torah|E], received through [GetScriptedCharacterByHistoryID('kehillah_sefer_author_moses').GetFirstNameNicknamed]. I prepare to read closely, attending to the wording of each passage and the questions it raises.",
})
TEXT["kehillah_learn_torah_journey.0001.desc"] = "[kehillah_journey_host.GetTitledFirstName] has welcomed me to this [kehillah_beit_midrash|E]. I have brought questions of my own, and here I may find someone or something to help me answer them."
TEXT["kehillah_learn_torah_journey.0001.desc.fallback"] = "I have reached the house of study. I will see what I can learn here before I turn for home."



# These are first readings, not claims of exhaustive interpretive mastery.
TEXT.update({
    "kehillah_study_mastered_work_tanakh_torah": "I reach the last verses of Deuteronomy, where [GetScriptedCharacterByHistoryID('kehillah_sefer_author_moses').GetFirstNameNicknamed] looks out over the land he will not enter. Having worked through [kehillah_torah|E], I can begin to set its laws and narratives beside one another. Many questions remain in the margins.",
    "kehillah_study_mastered_work_tanakh_neviim": "I have followed the Prophets from Joshua's campaigns to Malachi's warnings. The accounts of kings and kingdoms now stand beside the voices that judged them. I have reached their ending, though many of their questions remain my own.",
    "kehillah_study_mastered_work_mishnah": "I close the Mishnah. Its terse rulings have given me an outline of the law and introduced me to disputes that the text often leaves unresolved. I can return to those questions with a firmer sense of where they belong.",
    "kehillah_study_mastered_work_bavli_zeraim": "I finish Berakhot. Its discussions have carried familiar blessings and prayers into questions I had never thought to ask. I can now return to those passages with some knowledge of the arguments around them.",
    "kehillah_study_mastered_work_bavli_nezikin": "I finish Seder Nezikin. Damages, contracts and the claims of witnesses have occupied my table; even a declaration of [Glossary('hefker', 'KEHILLAH_GLOSS_HEFKER')] can become a dispute about another person's rights. The cases will be worth returning to.",
    "kehillah_study_mastered_work_mekhilta": "I close the Mekhilta. Its reading of Exodus, clause by clause, has shown me how much law the Sages could draw from a single word. I can follow the questions more readily now, even where I cannot yet settle them.",
})

TEXT.update({
    "kehillah_kodashim_study_absent": "I take up Seder Kodashim and its discussions of [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')]. The Temple service is absent, but the arguments about its offerings remain before me.",
    "kehillah_kodashim_study_restored": "I take up Seder Kodashim. With the Temple service restored, its discussions of [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')] bear on offerings once more being brought in Jerusalem.",
    "kehillah_kodashim_opening_absent": "I open Seder Kodashim, following its arguments about [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')] and the service of the absent Temple. What can I understand from the texts that have preserved it?",
    "kehillah_kodashim_opening_restored": "I open Seder Kodashim. The [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')] it discusses are again part of the Temple service; I must attend to the distinctions on which their performance depends.",
    "kehillah_kodashim_mastered_absent": "I finish Seder Kodashim with a clearer account of its arguments about [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')]. The service it describes is absent, but the questions its teachers asked can still guide another reading.",
    "kehillah_kodashim_mastered_restored": "I finish Seder Kodashim. Its distinctions have given me a better account of the [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')] now brought in Jerusalem. The living service will give me further questions to bring back to these pages.",
})

# 2026-12-17 (Daniel: the completion event "doesn't feel like a medieval Jew talking
# about his learning"; this is private study, not a course). Plain first person, the
# reader at his table; mechanics stay in the completion box and the tooltips.
D = "[ROOT.Char.Custom('KehillahDepthStepConcept')]"
TEXT.update({
    "kehillah_study_torah.0001.depth_step_desc": f"I have gone over {F} again by way of {D}. Questions that I could only put into words at the beginning of the course now have answers I can defend. I have a better grasp of how to read this work, though there is more to learn.",
    "kehillah_study_fundamentals_success_desc": f"I have gone through {F} from its beginning to its end. I know where each teaching stands and can find it without turning every page. What lies beneath the words I have not yet asked; that is for the next time I sit down to it.",
    "kehillah_study_fundamentals_failure_desc": f"I have gone through {F}, but it will not hold together in my mind. My notes break off where I lost the thread. I must go over it again, or find someone to go over it with me.",
    "kehillah_study_track_failure_desc": f"I have come to the end of {F} with my questions still standing. What I understood before, I keep; the step beyond it did not come. I must sit with it longer, or find a teacher who has walked this way.",
    "kehillah_study_torah.0001.later": "I will close the books for now.",
    "kehillah_study_torah.0001.later_tt": "Stop studying for now. What you have learned stays with you. Take up a book again from the Beit Midrash when you are ready.",
    "kehillah_depth.0001.desc": "Since I closed #italic [ROOT.Char.Custom('KehillahDepthPioneerWork')]#!, my notes on [ROOT.Char.Custom('KehillahDepthPioneerReading')] have not let me alone. What I found there no teacher of mine gave me, and whatever account I give of it must be my own.\\n\\nI could set it down for other readers, or first hear what questions my students would ask.",
})

GLOSS_WORDS = {"sugya": "SUGYA", "korbanot": "KORBANOT", "sefirot": "SEFIROT", "siyum": "SIYUM"}

def cultural_hovers(text):
    # Never rewrite expressions, scope identifiers, or localization references.
    pieces = re.split(r"(\[[^\]]*\])", text)
    for i in range(0, len(pieces), 2):
        for word, key in GLOSS_WORDS.items():
            pieces[i] = re.sub(r"\b" + word + r"\b", lambda m: "[Glossary('" + m[0] + "', 'KEHILLAH_GLOSS_" + key + "')]", pieces[i])
    return "".join(pieces)


def first_person(text):
    # Preserve book-specific detail while standardizing the existing closing prose.
    for old, new in [("You are", "I am"), ("you are", "I am"), ("You were", "I was"), ("you were", "I was"),
                     ("yourself", "myself"), ("Yourself", "Myself")]:
        text = text.replace(old, new)
    text = re.sub(r"\b(to|for|with|before|beside|behind|around|from|against) you\b", lambda m: m[1] + " me", text)
    text = re.sub(r"\b(asks|reminds|leaves|gives|shows|tells|allows|lets|makes|helps|teaches|taught|brings|draws|takes|leads|keeps|invites|offers|forbids|requires|permits|urges|calls) you\b", lambda m: m[1] + " me", text)
    text = re.sub(r"\byours\b", "mine", text)
    text = re.sub(r"\btaught I\b", "taught me", text)
    text = re.sub(r"\bYour\b", "My", text)
    text = re.sub(r"\byour\b", "my", text)
    return re.sub(r"\b[Yy]ou\b", "I", text)


def apply(root=ROOT):
    """Keep rewrites in their existing files, including generated localization."""
    root = Path(root)
    pending = dict(TEXT)
    for path in (root / "localization/english").rglob("*.yml"):
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig")
        changed = False
        for key in list(pending):
            pattern = re.compile(r"^(\s*)" + re.escape(key) + r':(?:\d+)? [^\r\n]*', re.M)
            if pattern.search(text):
                value = pending.pop(key)
                text = pattern.sub(lambda m: f'{m[1]}{key}:0 "{value}"', text)
                changed = True
        pattern = re.compile(r'^(\s*kehillah_study_torah\.(?:parshanut|talmudics|hashkafa)\.[^.]+_tt:0 ")(.*)("\s*)$', re.M)
        revised = pattern.sub(lambda m: m[1] + cultural_hovers(first_person(m[2])) + m[3], text)
        changed = changed or revised != text
        text = revised
        pattern = re.compile(r'^(\s*kehillah_study_torah\.0002\.[^.]+_desc:0 ")(.*)("\s*)$', re.M)
        revised = pattern.sub(lambda m: m[1] + cultural_hovers(first_person(m[2])) + m[3], text)
        changed = changed or revised != text
        text = revised
        if path.name == "kehillah_study_mastered_l_english.yml":
            pattern = re.compile(r'^(\s*kehillah_study_mastered_work_\w+:0 ")(.*)("\s*)$', re.M)
            revised = pattern.sub(lambda m: m[1] + cultural_hovers(first_person(m[2])) + m[3], text)
            changed = changed or revised != text
            text = revised
        if changed:
            path.write_bytes((b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b"") + text.encode("utf-8"))
    if pending:
        raise ValueError(f"Narrative keys not found: {sorted(pending)}")


if __name__ == "__main__":
    apply()
