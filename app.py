from flask import Flask, render_template, request, jsonify
import pickle
import json
import numpy as np

app = Flask(__name__)

# 1. Sab kuch load karo
with open('ipl_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('team_stats.json', 'r') as f:
    team_stats = json.load(f)
with open('ipl_2026_squads.json', 'r') as f:
    squads = json.load(f)
with open('player_stats.json', 'r') as f:
    player_stats = json.load(f)

# Superstar Mapping
custom_name_mapping = {
    'Rohit Sharma': 'RG Sharma', 'Hardik Pandya': 'HH Pandya', 'Sunil Narine': 'SP Narine',
    'Shreyas Iyer': 'SS Iyer', 'Ravindra Jadeja': 'RA Jadeja', 'KL Rahul': 'KL Rahul',
    'MS Dhoni': 'MS Dhoni', 'Virat Kohli': 'V Kohli', 'Jasprit Bumrah': 'JJ Bumrah',
    'Suryakumar Yadav': 'SA Yadav', 'Rashid Khan': 'Rashid Khan', 'Rishabh Pant': 'RR Pant',
    'Ruturaj Gaikwad': 'RD Gaikwad', 'Trent Boult': 'TA Boult', 'Kagiso Rabada': 'K Rabada',
    'Sanju Samson': 'SV Samson', 'Mitchell Starc': 'MA Starc', 'Varun Chakaravarthy': 'CV Varun'
}

def get_top_players(team_name, role):
    if team_name not in squads: return []
    current_squad = squads[team_name]
    valid_players = {}
    dataset_players = list(player_stats[role].keys())
    
    for squad_player in current_squad:
        k_name = custom_name_mapping.get(squad_player, squad_player)
        if k_name in dataset_players:
            valid_players[squad_player] = player_stats[role][k_name]
        else:
            name_parts = squad_player.split()
            if len(name_parts) >= 2:
                f_init, l_name = name_parts[0][0], name_parts[-1]
                for d_p in dataset_players:
                    if d_p.startswith(f_init) and l_name in d_p:
                        valid_players[squad_player] = player_stats[role][d_p]
                        break
    return sorted(valid_players.items(), key=lambda x: x[1], reverse=True)[:2]

@app.route('/')
def home():
    teams = list(team_stats['batting'].keys())
    return render_template('index.html', teams=teams)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    team1, team2 = data['team1'], data['team2']
    toss_winner, toss_decision = data['toss_winner'], data['toss_decision']

    # 1. IMPACT SCORE LOGIC (1 Wicket = 20 Runs)
    t1_bat = team_stats['batting'].get(team1, 0)
    t1_bowl = team_stats['bowling'].get(team1, 0)
    t1_impact = (t1_bat * 0.5) + (t1_bowl * 20 * 0.5)

    t2_bat = team_stats['batting'].get(team2, 0)
    t2_bowl = team_stats['bowling'].get(team2, 0)
    t2_impact = (t2_bat * 0.5) + (t2_bowl * 20 * 0.5)

    # 2. PROBABILITY CALCULATION
    total_impact = t1_impact + t2_impact
    if total_impact == 0:
        t1_prob, t2_prob = 50.0, 50.0
    else:
        t1_prob = (t1_impact / total_impact) * 100
        t2_prob = (t2_impact / total_impact) * 100

    # 3. TOSS BOOST (+2%)
    if toss_winner == team1:
        t1_prob += 2; t2_prob -= 2
    else:
        t2_prob += 2; t1_prob -= 2

    # Rounding and Clipping (Realism: 10% to 90%)
    t1_final = round(max(min(t1_prob, 90), 10), 2)
    t2_final = round(max(min(t2_prob, 90), 10), 2)

    # 4. AI INSIGHT GENERATOR
    ai_insight = ""
    if t1_final > t2_final:
        if t1_bowl > t2_bowl and t1_bat > t2_bat:
            ai_insight = f"💡 {team1} has a clear edge with all-round dominance in both batting ({t1_bat} runs) and bowling ({t1_bowl} wkts in last 5 matches)."
        elif t1_bowl > t2_bowl:
            ai_insight = f"💡 {team1} gets the upper hand primarily due to their lethal bowling form ({t1_bowl} wkts vs {t2_bowl} wkts)."
        else:
            ai_insight = f"💡 Strong batting momentum ({t1_bat} runs in last 5 matches) makes {team1} the slight favorite."
    elif t2_final > t1_final:
        if t2_bowl > t1_bowl and t2_bat > t1_bat:
            ai_insight = f"💡 {team2} has a clear edge with all-round dominance in both batting ({t2_bat} runs) and bowling ({t2_bowl} wkts in last 5 matches)."
        elif t2_bowl > t1_bowl:
            ai_insight = f"💡 {team2} gets the upper hand primarily due to their lethal bowling form ({t2_bowl} wkts vs {t1_bowl} wkts)."
        else:
            ai_insight = f"💡 Strong batting momentum ({t2_bat} runs in last 5 matches) makes {team2} the slight favorite."
    else:
        ai_insight = "💡 Both teams are evenly matched based on their recent form!"

    return jsonify({
        'team1': team1, 'team1_prob': t1_final,
        'team2': team2, 'team2_prob': t2_final,
        'ai_insight': ai_insight,
        'top_players': {
            'team1': {'batters': get_top_players(team1, 'batting'), 'bowlers': get_top_players(team1, 'bowling')},
            'team2': {'batters': get_top_players(team2, 'batting'), 'bowlers': get_top_players(team2, 'bowling')}
        }
    })

if __name__ == '__main__':
    app.run(debug=True)