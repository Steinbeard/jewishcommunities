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
    "kehillah_study_torah.0001.unmastered_desc": f"I have come to the end of {F}, and I could not yet explain its argument to anyone. I have marked the places where I lose it.",
    "kehillah_study_torah.0001.repeat_mastered_desc": f"Returning to {F} has drawn my attention to passages I once hurried past. My notes are fuller now, and several old questions have better answers.",
    "kehillah_study_torah.0001.repeat_mastered_desc_2": f"I have read {F} through again, and found distinctions in it that I had missed before.",
    "kehillah_study_torah.0001.repeat_unmastered_desc": f"I have read {F} again, and the hard passages are as hard as they were. I have forgotten nothing, but I may need a commentary or a teacher to go further.",
    "kehillah_study_torah.0001.depth_step_desc": f"I have gone over {F} again by way of [ROOT.Char.Custom('KehillahDepthStepConcept')]. Most of the questions I began with now have answers that I can defend, though there is more to learn.",
    "kehillah_study_torah.0001.how_chavruta": " [ROOT.Char.MakeScope.Var('kehillah_study_finished_partner').GetCharacter.GetTitledFirstName]'s questions have tested my account at every turn.",
    "kehillah_reading_choose_prompt": "\\n\\nThe text is familiar, but a closer reading may still yield something new. Which way of interpretation shall I follow?",
    "kehillah_reading_partner_ready": "\\nMy [kehillah_chavruta|E], [kehillah_study_chavrusa_candidate.GetTitledFirstName], takes a place across the table.",
    "kehillah_reading_no_open_reading": "\\n\\nI know the text's outline, but have yet to learn a way of pursuing it further. A teacher or a commentary may show me where to begin.",
    "kehillah_study_torah.0001.a": "Return to a familiar work.",
    "kehillah_study_torah.0001.retry": "Return to the questions I left unanswered.",
    "kehillah_study_torah.0001.later": "Put the books aside while I consider my next course.",
    "kehillah_study_torah.0001.later_tt": "End this course. Completed readings, depth and rewards are retained. Choose another course from the Beit Midrash when ready.",
    "kehillah_study_torah.0008.desc": "I have not finished [ROOT.Char.Custom('KehillahStudyCurrentWorkName')]. Shall I put it aside and begin [ROOT.Char.Custom('KehillahStudyPendingWorkName')] instead?",
    "kehillah_study_torah.0008.a_tt": "Begin a fresh course on the selected work. Unfinished course progress and its temporary insight are lost; completed readings and mastery depths are retained.",
    "kehillah_study_torah.0003.parshanut_or_talmudics_desc": f"I am reading {W}, and I remember a passage in another book that seems to say the opposite. I could find it and compare the two, or ask someone in my household whether I have read them right.",
    "kehillah_study_torah.0003.hashkafa_desc": f"I am reading {W}, and its argument contradicts one I met in another work of [kehillah_machshavah|E]. I would like to know which of them is right.",
    "kehillah_study_torah.0005.desc": "An earlier reader has written beside a difficult line: first a question, then an answer in another ink. I cannot identify the hand. The question, however, is one I have been asking myself.",
    "kehillah_study_torah.0006.desc": f"It is late and the lamp needs oil. I have spent the whole evening on one passage of {W}, and I almost understand it. I could stay up until I do, or sleep and come back to it tomorrow.",
    "kehillah_study_torah.0007.desc": "[kehillah_study_child.GetFirstName] has been watching me read, and puts a finger on the page. Why, [kehillah_study_child.GetSheHe] asks, do the sages disagree over something so small?\\n\\nI do not have a ready answer.",
    "kehillah_study_course.0001.desc": f"For three evenings I have come back to the same passage of {W}. Every way I read it leaves one word out, and the commentaries I have pass over that line without a remark.",
    "kehillah_study_course.0001.desc_mentor_read": "\\n\\n[kehillah_course_mentor.GetTitledFirstName] has read this book through, and may remember how the line is taken.",
    "kehillah_study_course.0001.desc_mentor": "\\n\\n[kehillah_course_mentor.GetTitledFirstName] has not read this book, but has read more than anyone else in my household.",
    "kehillah_study_course.0002.desc": f"[kehillah_course_chavruta.GetTitledFirstName], my study partner, reads three lines of {W} one way and I read them another, and neither of us will move. Our [Glossary('machloket', 'KEHILLAH_GLOSS_MACHLOKET')] has gone on since the afternoon prayer.",
    "kehillah_study_course.0002.desc_long": "\\n\\nWe have finished a book together before this one, and I know [kehillah_course_chavruta.GetSheHe] does not hold to a reading without a reason.",
    "kehillah_study_course.0002.desc_longer": "\\n\\nWe have studied several books together. When [kehillah_course_chavruta.GetFirstName] will not give way, [kehillah_course_chavruta.GetSheHe] has usually found something I missed.",
    "kehillah_study_course.0003.desc": f"Halfway down a page of {W} the sense breaks off. A word has dropped out of my copy, or two lines have run together. As it is written, the sentence cannot be right.",
    "kehillah_study_course.0003.desc_sofer": "\\n\\n[kehillah_course_sofer.GetTitledFirstName], our [kehillah_sofer|E], could compare the page with another copy.",
    "kehillah_study_course.0004.desc_lord": f"At court, [kehillah_course_lord.GetTitledFirstName] saw me with {W} and asked what is in it, and whether it says anything about [kehillah_course_lord.GetFaith.GetAdherentNamePlural]. Our community lives on [kehillah_course_lord.GetHerHis] land.",
    "kehillah_study_course.0004.desc": f"At [kehillah_course_lord.GetTitledFirstName]'s court, [kehillah_course_guest.GetTitledFirstName] saw me with {W} and asked what is in it. [kehillah_course_guest.GetSheHe|U] also wants to know whether it says anything about [kehillah_course_guest.GetFaith.GetAdherentNamePlural].",
    "kehillah_study_course.0004.desc_end": "\\n\\nWhatever I answer will be repeated at that court.",
    "kehillah_study_course.0005.desc": f"I fell asleep over {W} and dreamt of it. The letters stood up from the page and gathered into the Name that may not be said aloud. I woke with the shape of it still before my eyes.",
    "kehillah_study_course.0006.desc": f"{W} decides a question one way, and our community's [Glossary('minhag', 'KEHILLAH_GLOSS_MINHAG')] decides it the other. I had meant to leave the difference in the margin. Then [kehillah_course_asker.GetTitledFirstName] came to me this morning with exactly that case, and wants an answer before the next market day.",
    "kehillah_study_course.0007.desc": f"A word in {W} occurs nowhere else that I know of. The plain sense of the verse depends on it, and the translations I have give it three different meanings.",
    "kehillah_study_course.0007.b": "Follow the Aramaic of Targum Onkelos.",
    "kehillah_study_course.0008.desc": f"Read through [kehillah_reading_remez|E], a passage of {W} becomes an account of the soul and the body, as the philosophers read such passages. It is a strong reading, and it leaves the story the verse actually tells with little to do.",
    "kehillah_study_course.0009.desc": f"I am to give the sermon in the synagogue this [Glossary('Shabbat', 'KEHILLAH_GLOSS_SHABBAT')], and one midrash in {W} would carry it. It takes a verse everyone in the congregation knows and ties it to this week's Torah portion.",
    "kehillah_study_course.0010.desc": f"Two passages of {W} cannot both be right as they stand: one assumes what the other denies. The text answers the difficulty in a single line, and I do not find the answer convincing.",
    "kehillah_study_course.0011.desc": f"I have taken to reading {W} in the hour before the morning prayer, and it has changed how I pray. I say the words more slowly now, and keep my mind on each one.",
    "kehillah_study_course.0012.desc": f"Those who study {W} for its secrets say the reader must prepare first: days of fasting, immersion, and the recitation of holy names, until the soul may go up and see the heavens. So far I have only read it.",
    "kehillah_sheelah.0011.desc": "[kehillah_study_student.GetTitledFirstName] has sent me a [Glossary('she’elah', 'KEHILLAH_GLOSS_SHEELAH')] about [kehillah_study_student.Custom('KehillahStudyCurrentWorkName')]. [kehillah_study_student.GetSheHe|U] has copied out the passage, with [kehillah_study_student.GetHerHis] own attempts to explain it. How much of an answer shall I send?",
    "kehillah_sheelah.0012.full": "[kehillah_study_teacher.GetTitledFirstName] has sent me a long letter about the passage I could not explain. [kehillah_study_teacher.GetSheHe|U] goes through the argument step by step and shows me where I went wrong.",
    "kehillah_sheelah.0012.brief": "[kehillah_study_teacher.GetTitledFirstName] has written back about the passage I could not explain. The answer is short, but it shows me where I lost my way, and I can go on to the next page.",
    "kehillah_sheelah.0012.declined": "[kehillah_study_teacher.GetTitledFirstName] has written back, but only to say that [kehillah_study_teacher.GetSheHe] cannot help me with the passage. I must ask someone else, or work it out alone.",
    "kehillah_sheelah.0012.moved_on": "[kehillah_study_teacher.GetTitledFirstName]'s reply has come, but I have since put that book aside. I will keep the letter for when I return to it.",
    "kehillah_sheelah.0012.mastery_tt": "Your study advances, and you are more likely to master this book.",
    "kehillah_reading_read.0001.desc": "I have reached the end of #italic [GetPlayer.Custom('KehillahReadOfferWork')]#!. Its use of [GetPlayer.Custom('KehillahReadOfferReading')] has become familiar enough for me to try the method elsewhere. Whether to make its conclusions my own is a further question.",
    "kehillah_reading_read.0001.a": "I will put this way of reading to use.",
    "kehillah_reading_read.0001.b": "I have read it closely enough to frame my objections.",
    "kehillah_reading_read.0002.desc": "This course has given my studies a firmer foundation. I have not received [kehillah_semikha|E], nor answered every question in the work, but I can now take a place among those who devote themselves to learning. Will I make that devotion a larger part of my life?",
    "kehillah_reading_read.0003.desc": "In my studies under [kehillah_read_rebbe.GetTitledFirstName], I have repeatedly met [GetPlayer.Custom('KehillahTeachOfferReading')]. I can now explain what questions the method asks of a passage and how it tests an answer. I must decide what place to give it in my own studies.",
    "kehillah_depth.0003.desc": "I taught [kehillah_depth_talmid.GetName] to study through [ROOT.Char.Custom('KehillahDepthSurpassedReading')]. Now [kehillah_depth_talmid.GetSheHe] has sent me an account of #italic [ROOT.Char.Custom('KehillahDepthSurpassedWork')]#! that goes beyond what I could teach. How shall I answer a student who has carried the work further?",
    "kehillah_review.0001.desc": "I have read #italic [GetPlayer.Custom('KehillahReviewWork')]#! to the end. If I write a [Glossary('haskamah', 'KEHILLAH_GLOSS_HASKAMAH')] for it, a letter of approval, it will be copied into the front of the book, and every reader will see my name there. Do I think well enough of it?",
    "kehillah_review.0001.a.tt": "Your approbation raises the work's [kehillah_book_standing|E] in your rite. From then on, your [piety|E] rises and falls with the book.",
    "kehillah_minds.0001.desc": "I have been reading #italic [GetPlayer.Custom('KehillahMindsWork')]#!, and I cannot put its argument for [GetPlayer.Custom('KehillahMindsTenet')] out of my head. I did not hold with it before, and I have no good answer to it.",
    "kehillah_review.0010.desc": "I was taught to reject what #italic [GetPlayer.Custom('KehillahReviewWork')]#! teaches. Now I am in the middle of it, and the author argues better than I was told. Should I go on reading?",
    "kehillah_learn_torah_journey.0001.desc": "[kehillah_journey_host.GetTitledFirstName] has welcomed me to this [kehillah_beit_midrash|E] and told me to make use of its shelves. What shall I read while I am here?",
    "kehillah_learn_torah_journey.0001.desc.fallback": "I have been given a place among the readers of this library. Its shelves may hold a text, or a commentary, that my own library lacks. I should decide what I hope to learn before choosing a book.",
    "kehillah_learn_torah_journey.0005.desc": "Their shelves hold more than I could read in one visit. I take down a few books and leaf through them. Which shall I study while I am here?",
    "kehillah_learn_torah_journey.0006.desc": "[kehillah_journey_host.GetName] has shown me round the shelves of the [kehillah_journey_destination_title.GetNameNoTooltip]. Several of the books are not in our library at home. Our sofer could make a copy from one of theirs, and I could go on reading it there.",
    "kehillah_learn_torah_journey.0006.desc.fallback": "Several of the books on these shelves are not in our library at home. Our sofer could make a copy from one of theirs, and I could go on reading it there.",
    "kehillah_learn_torah_journey.0010.desc": "Other communities have books in their libraries that I have yet to master. I could travel to one of them and study there. Where shall I go?",
    "kehillah_learn_torah_journey.0010.desc.none": "I know of no library with a book that I have yet to master. I could still travel to find a teacher, or to go deeper into a book I know.",
    "kehillah_learn_torah_journey.0033.desc": "I have finished my book here. [kehillah_visit_new_rebbe.GetName] put up with my questions all the way through it, and now offers to go on teaching me by letter after I am home. Shall I take [kehillah_visit_new_rebbe.GetHerHim] as my [kehillah_rebbe|E]?",
}

TEXT.update({
    "kehillah_study_course.0002.a": "Let me show where the text supports my answer.",
    "kehillah_study_course.0005.a": "Write down what I saw before it fades.",
    "kehillah_study_course.0005.b": "Fast today, and pray before I open the book again.",
    "kehillah_study_course.0006.c": "Ask [kehillah_course_asker.GetFirstName] to wait while I work through both.",
    "kehillah_study_course.0009.a": "I will preach it myself.",
    "kehillah_study_course.0009.c": "Keep the midrash for my own study.",
    "kehillah_study_course.0011.b": "Let me ask [kehillah_course_spouse.GetTitledFirstName] to read it with me.",
    "kehillah_study_course.0011.c": "I will return to my usual hours of study.",
    "kehillah_study_course.0050.desc": f"I am about to begin {W}, and I have no one to study it with. A [kehillah_chavruta|E] would read the text aloud with me, question each line and argue it through. Whoever I ask now will sit with me for this book and the ones after it.",
    "kehillah_study_course.0050.desc_1": "\\n\\n[kehillah_chavruta_c1.GetTitledFirstName] is the most learned reader in my household.",
    "kehillah_study_course.0050.desc_2": "\\n\\nThe most learned readers in my household are [kehillah_chavruta_c1.GetTitledFirstName] and [kehillah_chavruta_c2.GetTitledFirstName].",
    "kehillah_study_course.0050.desc_3": "\\n\\nI could ask [kehillah_chavruta_c1.GetTitledFirstName], [kehillah_chavruta_c2.GetTitledFirstName], or [kehillah_chavruta_c3.GetTitledFirstName], the most learned readers in my household.",
})

TEXT.update({
    "kehillah_learn_torah_journey.0030.desc_term": "After the first lecture, [kehillah_visit_teacher.GetTitledFirstName] introduces me to [kehillah_visit_fellow_1.GetTitledFirstName]. We are to read together and bring our teacher the questions we cannot settle between ourselves.",
    "kehillah_learn_torah_journey.0030.desc_teacher_only": "[kehillah_visit_teacher.GetTitledFirstName] will guide my study of [ROOT.Char.Custom('KehillahStudyCurrentWorkName')] during this stay. I have no partner for this course, but I can bring the teacher questions of my own.",
    "kehillah_learn_torah_journey.0030.desc_fellows_only": "I have found no teacher for this course, but the tables are full of readers. [kehillah_visit_fellow_1.GetTitledFirstName] makes room for me on the bench. We will read the book together and argue over it.",
    "kehillah_learn_torah_journey.0030.desc_alone": "No one here is free to teach me or to read with me. I open [ROOT.Char.Custom('KehillahStudyCurrentWorkName')] and begin by myself.",
    "kehillah_learn_torah_journey.0020.desc": "This is not the first time I have come to study with [kehillah_maskil_teacher.GetName]. [kehillah_maskil_teacher.GetSheHe|U] has heard me explain a verse and answer the objections to it, and now [kehillah_maskil_teacher.GetSheHe] calls me maskil, the title we Karaites give to a scholar who is fit to teach.",
    "kehillah_study_torah.parshanut.tanakh_torah_tt": "Before me lie the laws and narratives of [kehillah_torah|E], received through [GetScriptedCharacterByHistoryID('kehillah_sefer_author_moses').GetFirstNameNicknamed]. I prepare to read closely, attending to the wording of each passage and the questions it raises.",
})
TEXT["kehillah_learn_torah_journey.0001.desc"] = "[kehillah_journey_host.GetTitledFirstName] has welcomed me to this [kehillah_beit_midrash|E] and told me to make use of its shelves. What shall I read while I am here?"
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
    "kehillah_kodashim_study_absent": "I take up Seder Kodashim and its arguments about the [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')]. The altar is gone, but the arguments are all here.",
    "kehillah_kodashim_study_restored": "I take up Seder Kodashim. The [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')] it argues about are being brought in Jerusalem again, so the answers matter to more than scholars.",
    "kehillah_kodashim_opening_absent": "I open Seder Kodashim, the laws of [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')]. Its first case is an offering slaughtered with the wrong offering in mind: is it still valid? No priest has had to ask since the Temple burned.",
    "kehillah_kodashim_opening_restored": "I open Seder Kodashim, the laws of [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')]. Its first case is an offering slaughtered with the wrong offering in mind: is it still valid? The priests in Jerusalem must ask that again.",
    "kehillah_kodashim_mastered_absent": "I have finished Seder Kodashim. I know now which [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')] may be eaten, by whom and until what hour, though none has been offered since the Temple burned.",
    "kehillah_kodashim_mastered_restored": "I have finished Seder Kodashim. Now, when I hear how the [Glossary('korbanot', 'KEHILLAH_GLOSS_KORBANOT')] are brought in Jerusalem, I know why each thing is done, and I have questions for the priests.",
})

# 2026-12-17 (Daniel: the completion event "doesn't feel like a medieval Jew talking
# about his learning"; this is private study, not a course). Plain first person, the
# reader at his table; mechanics stay in the completion box and the tooltips.
D = "[ROOT.Char.Custom('KehillahDepthStepConcept')]"
TEXT.update({
    "kehillah_study_torah.0001.depth_step_desc": f"I have gone over {F} again by way of [ROOT.Char.Custom('KehillahDepthStepConcept')]. Most of the questions I began with now have answers that I can defend, though there is more to learn.",
    "kehillah_study_fundamentals_success_desc": f"I have finished {F}. I know my way around its pages now, and can find a passage when I need it. Next time I can ask what it means.",
    "kehillah_study_fundamentals_failure_desc": f"I have read {F} to the end, but I lost the thread along the way. I should read it again, or find someone who can explain it to me.",
    "kehillah_study_track_failure_desc": f"I have studied {F} again, but I understand it no better than before. I need more time with it, or a teacher who knows this way of reading.",
    "kehillah_study_torah.0001.later": "I will close the books for now.",
    "kehillah_study_torah.0001.later_tt": "Stop studying for now. What you have learned stays with you. Take up a book again from the Beit Midrash when you are ready.",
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
