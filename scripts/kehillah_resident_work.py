"""Resident employment and bounded shared-household accounting, generated with posts."""


def worker_cache(b):
    k, category = b['key'], b['category']
    if category == 4:
        changes = 'change_variable = { name = kehillah_household_service_workers add = 1 }'
    else:
        flag = {1: 'workshop', 2: 'venture', 3: 'credit'}[category]
        changes = f'''change_variable = {{ name = kehillah_household_commercial_workers add = 1 }}
 set_variable = {{ name = kehillah_household_has_{flag} value = 1 }}
 if = {{ limit = {{ var:kehillah_household_strongest_work < scope:kh_business_owner.kehillah_resident_{k}_work_value }}
  set_variable = {{ name = kehillah_household_strongest_work value = scope:kh_business_owner.kehillah_resident_{k}_work_value }}
 }}'''
    return f'''     if = {{ limit = {{ kehillah_business_household_member_of_trigger = {{ TITLE = scope:kh_business_title }} }}
      house = {{ {changes} }}
     }}'''


def people_gui():
    return '''type kehillah_resident_people = vbox {
 spacing = 6
 ignoreinvisible = yes
 text_multi = { max_width = 496 autoresize = yes text = "kehillah_resident_people_intro" using = Font_Size_Small tooltip = "kehillah_resident_support_tt" }
 scrollbox = { size = { 504 420 }
  blockoverride "scrollbox_content" { vbox = { spacing = 6
   datamodel = "[Title.MakeScope.GetList('kehillah_resident_workers')]"
   item = { widget = {
    datacontext = "[Scope.Char]"
    size = { 484 108 }
    background = { using = Background_Area_Dark }
    portrait_head_small = { position = { 6 16 } scale = 0.6 datacontext = "[Character.Self]" }
    text_single = { position = { 66 4 } size = { 406 22 } autoresize = no text = "[Character.GetShortUIName]" using = Font_Size_Medium }
    text_single = { position = { 66 28 } size = { 406 20 } autoresize = no text = "[Character.Custom('KehillahResidentWorkState')]" using = Font_Size_Small }
    text_single = { position = { 66 50 } size = { 406 20 } autoresize = no text = "[Character.Custom('KehillahResidentAffiliation')]" using = Font_Size_Small tooltip = "kehillah_resident_support_tt" }
    button_standard = { position = { 66 74 } size = { 110 26 } text = "kehillah_resident_view_posts"
     onclick = "[GetVariableSystem.Clear('kehillah_posts_people')]"
     onclick = "[GetVariableSystem.Clear('kehillah_posts_plan')]"
    }
   } }
   widget = { size = { 10 60 } }
  } }
 }
}
'''


def build_resident_work(posts, write, loc):
    values = '''# House scope: strongest commercial livelihood plus diminishing extra earners.
kehillah_household_commercial_workers_value = { value = 0 if = { limit = { has_variable = kehillah_household_commercial_workers } value = var:kehillah_household_commercial_workers } }
kehillah_household_service_workers_value = { value = 0 if = { limit = { has_variable = kehillah_household_service_workers } value = var:kehillah_household_service_workers } }
kehillah_household_strongest_work_value = { value = 0 if = { limit = { has_variable = kehillah_household_strongest_work } value = var:kehillah_household_strongest_work } }
kehillah_household_additional_earners_value = {
 value = 0
 if = { limit = { kehillah_household_commercial_workers_value >= 2 } add = 5 }
 if = { limit = { kehillah_household_commercial_workers_value >= 3 } add = 2.5 }
}
kehillah_household_resident_work_value = {
 value = kehillah_household_strongest_work_value
 add = kehillah_household_additional_earners_value
 min = 0 max = 35
}
kehillah_resident_stipend_month_value = 0.1
kehillah_resident_stipend_quarter_value = { value = kehillah_resident_stipend_month_value multiply = 3 }
# Leader scope: expense equivalent, not another native income modifier.
kehillah_resident_support_cost_value = {
 value = 0
 every_courtier = {
  limit = { kehillah_business_worker_trigger = yes kehillah_has_business_position_trigger = yes NOT = { kehillah_business_local_household_trigger = { TITLE = prev.primary_title } } }
  add = kehillah_resident_stipend_month_value
 }
}
kehillah_resident_support_due_value = {
 value = 0
 every_courtier = {
  limit = { kehillah_business_worker_trigger = yes kehillah_has_business_position_trigger = yes NOT = { kehillah_business_local_household_trigger = { TITLE = prev.primary_title } } NOT = { has_variable = kehillah_resident_paid_recently } }
  add = kehillah_resident_stipend_quarter_value
 }
}
'''
    custom = '''KehillahResidentAffiliation = {
 type = character
 text = { trigger = { house ?= { has_variable = kehillah_household_ruling exists = var:kehillah_household_of.holder } is_courtier_of = house.var:kehillah_household_of.holder } localization_key = kehillah_resident_leading }
 text = { trigger = { house ?= { kehillah_household_economic_trigger = yes } is_courtier_of = house.var:kehillah_household_of.holder } localization_key = kehillah_resident_family }
 text = { trigger = { always = yes } localization_key = kehillah_resident_independent fallback = yes }
}
KehillahResidentWorkState = {
 type = character
 text = { trigger = { kehillah_has_business_position_trigger = yes } localization_key = kehillah_resident_employed }
 text = { trigger = { has_variable = kehillah_post_assignment_cooldown } localization_key = kehillah_resident_committed }
 text = { trigger = { always = yes } localization_key = kehillah_resident_available fallback = yes }
}
'''
    for b in posts:
        k = b['key']
        values += f'kehillah_resident_{k}_work_value = {{\n'
        if b['category'] == 1:
            values += ' value = 20\n add = { value = kehillah_bd_workshops_value multiply = 0.05 max = 10 }\n'
        elif b['category'] == 2:
            values += ' value = 15\n'
        elif b['category'] == 3:
            values += ' value = 10\n add = { value = kehillah_lending_table_tier_value multiply = 4 }\n add = { value = kehillah_bd_charter_economic_privileges_value multiply = 0.1 }\n'
        else:
            values += ' value = 0\n'
        values += '}\n'
        custom += f'''KehillahBusiness{k.title()}Affiliation = {{
 type = character
 text = {{ trigger = {{ primary_title ?= {{ exists = var:kehillah_business_{k}_operator }} }} localization_key = kehillah_resident_{k}_affiliation }}
 text = {{ trigger = {{ always = yes }} localization_key = kehillah_resident_no_operator fallback = yes }}
}}
'''
        loc[f'kehillah_resident_{k}_affiliation'] = f"[ROOT.Char.GetPrimaryTitle.MakeScope.Var('kehillah_business_{k}_operator').Char.Custom('KehillahResidentAffiliation')]"
    effects = '''# UI-safe derived state: no money, experience or asset growth.
kehillah_resident_work_refresh_effect = {
 primary_title = {
  clear_variable_list = kehillah_resident_workers
  every_in_list = {
   variable = kehillah_households
   # Retire family-wide commitments; relatives now have independent careers.
   remove_variable = kehillah_household_assignment_cooldown
   if = { limit = { var:kehillah_household_has_workshop = 1 } set_variable = { name = kehillah_household_assignment value = 1 } }
   else_if = { limit = { var:kehillah_household_has_venture = 1 } set_variable = { name = kehillah_household_assignment value = 2 } }
   else_if = { limit = { var:kehillah_household_has_credit = 1 } set_variable = { name = kehillah_household_assignment value = 3 } }
   else_if = { limit = { var:kehillah_household_service_workers > 0 } set_variable = { name = kehillah_household_assignment value = 4 } }
  }
 }
 every_courtier = {
  limit = { kehillah_business_worker_trigger = yes }
  scope:kh_business_title = { add_to_variable_list = { name = kehillah_resident_workers target = prev } }
 }
}
# Character leader scope, called only from guarded quarterly household settlement.
# A transfer from existing funds, not a salary modifier plus another payout.
kehillah_resident_support_settle_effect = {
 save_scope_as = kh_resident_pay_leader
 primary_title = { save_scope_as = kh_resident_pay_title }
 # Reserve against all due support, so court iteration order cannot favor anyone.
 save_scope_value_as = { name = kh_resident_funded value = { value = 0 if = { limit = { gold >= kehillah_resident_support_due_value } value = 1 } } }
 every_courtier = {
  limit = {
   kehillah_business_worker_trigger = yes
   kehillah_has_business_position_trigger = yes
   NOT = { kehillah_business_local_household_trigger = { TITLE = scope:kh_resident_pay_title } }
   NOT = { has_variable = kehillah_resident_paid_recently }
  }
  # Attempt at most once per season, even when funds are insufficient.
  set_variable = { name = kehillah_resident_paid_recently value = yes days = 80 }
  if = {
   limit = { scope:kh_resident_funded = 1 }
   scope:kh_resident_pay_leader = { add_gold = { value = kehillah_resident_stipend_quarter_value multiply = -1 } }
   add_gold = kehillah_resident_stipend_quarter_value
  }
 }
}
'''
    loc.update({
        'kehillah_businesses_available': "Available residents: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_business_unassigned_count_value')|0]",
        'kehillah_businesses_roster_summary': "Filled: [Character.GetPrimaryTitle.MakeScope.ScriptValue('kehillah_business_staffed_count_value')|0]/[Character.GetPrimaryTitle.MakeScope.ScriptValue('kehillah_business_built_count_value')|0] · Available residents: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_business_unassigned_count_value')|0]",
        'kehillah_businesses_intro': 'People hold posts; households share productive assets. Relatives may work independently. Institutional work supports its own pillar.',
        'kehillah_business_personal_commitment_tt': 'Free of a personal post commitment. Voluntary dismissal retains this person’s two-year commitment; relatives remain free to work.',
        'kehillah_businesses_terms': 'One post per person · Shared family wealth · Personal experience',
        'kehillah_businesses_commitment': 'The worker commits for two years. Voluntary dismissal retains their commitment, never their relatives’. Forced vacancy or departure releases it.',
        'kehillah_resident_people_intro': "Resident workers and their livelihoods. Support for workers outside local households: [DomicileWindow.GetCharacter.MakeScope.ScriptValue('kehillah_resident_support_cost_value')|2] [gold_i]/month equivalent.",
        'kehillah_resident_support_tt': '#T Livelihood and support#!\\nRegistered families pool their livelihood once; several commercial workers improve sustainable wealth with diminishing returns. Institutional posts do not add a commercial wealth bonus.\\n\\nAn employed resident outside a local household receives 0.10 gold/month equivalent, paid quarterly from communal funds when affordable. This cost is separate from displayed operating income. The treasury must cover all support due this season; otherwise support is skipped for everyone, with no arrears. Leading-family workers receive no extra stipend. Private purses never count as productive household wealth.',
        'kehillah_posts_people': 'People',
        'kehillah_resident_view_posts': 'View posts',
        'kehillah_resident_leading': 'Leading family · no additional support',
        'kehillah_resident_family': 'Shared livelihood: [ROOT.Char.GetHouse.GetNameNoTooltip]',
        'kehillah_resident_independent': 'Independent resident · 0.10/month support while employed',
        'kehillah_business_base_income_tt': '#T Premises and livelihoods#!\\nOperating income is before resident support. Registered families share one household livelihood; extra commercial earners have diminishing returns. A resident outside a local household receives 0.10 gold/month equivalent from communal funds, paid quarterly when the whole support batch is affordable. Private purses do not add Affluence. Institutional work supports its own pillar.',
        'kehillah_resident_employed': "[ROOT.Char.Custom('KehillahHouseholdLivelihood')]",
        'kehillah_resident_committed': 'Personal commitment · not available for a new post',
        'kehillah_resident_available': 'Available for a post',
        'kehillah_resident_no_operator': 'Select an eligible resident in the native appointment picker.',
    })
    write('common/script_values/kehillah_resident_work_values.txt', values)
    write('common/scripted_effects/kehillah_resident_work_effects.txt', effects)
    write('common/customizable_localization/kehillah_resident_work_custom_loc.txt', custom)
