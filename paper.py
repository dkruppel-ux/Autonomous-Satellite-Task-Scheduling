data = {4: ['Abstract'], 5: ['When a satellite misses a downlink, routine images can occupy the storage needed for a later urgent observation. This study tests whether a state-dependent schedule can protect that opportunity and how closely a simple storage rule can match it. A discrete simulation compares policies on 200 synthetic days and evaluates the selected rule on 200 new days. Each day offers 45 observations and 15 contacts, each with a 25% loss probability in the primary experiment. On the new days, the adaptive planner delivered 12.88 urgent images per day against 11.71 for a fixed schedule. Both delivered 22.60 images in total per day. Protecting four of six buffer positions from routine captures achieved 12.845 urgent deliveries per day and tied the planner on 193 days. Under these assumptions, the main benefit of adapting the schedule was a change in which images reached the ground. A simple admission rule recovered most of that benefit.'], 6: [1, 'Figure 1. Holdout results over 200 days. Dark teal shows urgent images and light blue shows routine images. Each urgent delivery earns five points and each routine delivery earns one.'], 7: ['Research question'], 8: ['How much does access to the current spacecraft state improve delivery of high-priority observations when a planned contact fails? A second comparison asks how much of that gain requires a full planning algorithm once a storage rule has been tuned.'], 9: ['Keywords   /   satellite scheduling, onboard autonomy, dynamic programming, Earth observation', 9.4], 11: ['An observation request can fail before the camera takes an image. If earlier files occupy every storage position, even perfect pointing and an available target cannot rescue the request. This makes the decision to accept a routine capture part of the downlink problem.'], 12: ['Space Mission Analysis and Design connects data handling, power, communications and automation across subsystem boundaries [1]. Ferrari et al. distinguish observation scheduling, communication scheduling and their joint treatment [2]. The EO-1 Autonomous Sciencecraft Experiment provides a flight example of onboard planning and execution [3]. The present experiment isolates one decision within that larger problem – which images to admit when future transmission capacity is uncertain.'], 13: ['A controlled daily workload'], 14: ['Each trial starts with an empty buffer and a full battery. Fifteen 96-minute cycles fill one day. Each cycle has three distinct imaging slots drawn uniformly without replacement from its first nine six-minute intervals. Each request independently has a 30% chance of being urgent. One contact follows, with equal probability of starting at minute 54 or 84.'], 15: [2, 'Figure 2. Opportunity calendar for seed 0. Read each row from left to right, then move down one cycle. The shaded interval represents eclipse. Three of the fifteen scheduled contacts are lost.'], 16: ['The calendar is synthetic. Repeating the same cycle length and placing all observations before each contact keeps the decision structure interpretable. No orbital propagation, station visibility calculation or flight telemetry enters the experiment.'], 18: ['The simulator advances in 240 six-minute slots. At each slot the spacecraft may idle or execute the available event. A capture creates one file. A successful contact can return one or two files, always serving urgent images first. Files cannot be deleted to free space. A request that is declined expires at the end of its slot.'], 19: [[['Parameter', 'Reference value', 'Modelling consequence'], ['Day and night', '60 min / 36 min', 'Ten sunlit slots and six in eclipse'], ['Stored energy', '60 Wh initially', '18 Wh absolute lower limit'], ['Net energy when idle', '+2 or −3 Wh per slot', 'Equivalent to +20 W or −30 W'], ['Active energy cost', '1 Wh extra per action', 'Same cost for one or two files sent'], ['Data buffer', '6 equal-sized files', 'Three full contacts to empty it'], ['Workload', '45 requests per day', 'Expected urgent count of 13.5'], ['Downlink', '15 contacts per day', 'At most 30 deliveries without losses']], [140, 145, 210]], 20: ['Table 1. Scenario inputs selected to create contention. Energy increments already include the background load. File counts represent effective queue capacity, independent of physical memory size.'], 21: ['Energy feasibility'], 22: ['E(t + 1) = min { B,  E(t) + g(t) − a(t) }'], 23: ['B is battery capacity in Wh, g is the net idle increment and a is one Wh for a capture or transmission and zero otherwise. The model credits generation and subtracts activity demand before clipping the result at capacity. Excess charge is discarded.'], 24: ['The battery must hold at least 36 Wh at eclipse entry to cover 18 Wh of idle demand and retain the 18 Wh floor. Earlier in sunlight the guard falls by 2 Wh for each remaining sunlit slot. In eclipse the guard equals 18 Wh plus 3 Wh per remaining dark slot. The controller rejects an action if the resulting energy falls below this guard.'], 25: ['Mission objective'], 26: ['J = 5U + R = D + 4U,     where D = U + R'], 27: ['U and R count urgent and routine images delivered by midnight. Files left onboard earn zero. The 5-to-1 weighting represents a preference, not an economic valuation. When two policies deliver the same total D, replacing one routine image with an urgent one adds exactly four points. Reporting both counts makes that assumption visible.'], 29: ['The fixed and adaptive schedulers share the same nominal optimisation. Both know the complete request calendar and assume every future contact will succeed. Only the adaptive scheduler changes its choice when the actual buffer or battery differs from the planned state. This pairing isolates the value of feedback.'], 30: [[['Policy', 'Capture decision', 'Transmission decision'], ['Fixed', 'Replay nominal capture commands', 'Replay planned count if available'], ['Greedy', 'Accept every feasible request', 'Send up to two files'], ['Reserve 2', 'Protect two positions from routine use', 'Send up to two files'], ['Adaptive', 'Look up action for current state', 'Use current state and nominal future'], ['Oracle', 'Optimise with all losses revealed', 'Use actual future contacts']], [85, 211, 199]], 31: ['Table 2. Every policy obeys the same energy and buffer guards. A lost contact performs no action. The oracle is a perfect-information benchmark unavailable to an operator.'], 32: ['Backward dynamic programming'], 33: ['The state s = (e, r, u) records integer energy above the floor and the counts of routine and urgent files in storage. At each slot t, feasible actions form the set A(t, s). The transition F applies the energy equation and queue update. For a terminal value of zero, the recursion is'], 34: ['V(t, s) = max  [ 100 j(a) − c(a) + V(t + 1, F(s, a)) ]     for a in A(t, s)'], 35: ['Here j is the immediate delivery score and c is one for a capture and zero otherwise. A day contains at most 45 captures, so the factor of 100 makes even one delivery point more valuable than any capture saving. Among equal scores the planner therefore minimises captures. Remaining ties favour the smaller action, starting with idle.'], 36: ['Execution and memory'], 37: ['The solver stores a nominal action for every slot and state. Fixed execution follows the actions along the no-loss trajectory, subject to feasibility. Adaptive execution reads the entry indexed by the measured state after every transition. It can respond to past failures without forecasting their probability or solving the problem again onboard.'], 38: ['Six buffer positions allow 28 pairs of file counts. With 43 energy levels, the table has 240 × 28 × 43 = 288,960 entries. One byte per action requires about 282 KiB, excluding working memory. This is a storage estimate for the model. Flight processor timing remains untested.'], 40: ['The first 200 days use seeds 0–199. For each day, all policies see identical requests, contact times and outages. Each contact fails independently with probability 0.25. The sample contains 721 failures in 3,000 scheduled contacts, leaving 2,279 successful passes and space for 4,558 files.'], 41: [[['Policy', 'Delivered', 'Urgent', 'Routine', 'Score', 'Min. Wh'], ['Fixed', '22.79', '11.920', '10.870', '70.47', '33.01'], ['Greedy', '22.79', '8.290', '14.500', '55.95', '33.10'], ['Reserve 2', '22.79', '12.550', '10.240', '72.99', '34.25'], ['Adaptive', '22.79', '13.015', '9.775', '74.85', '35.46'], ['Oracle', '22.79', '13.025', '9.765', '74.89', '35.29']], [100, 85, 80, 80, 75, 75]], 42: ['Table 3. Daily means across the first 200 trials. The final column averages each day’s lowest stored energy. Urgent and routine counts retain three decimals so the totals can be reconstructed.'], 43: ['Every policy filled both positions on every successful pass in this experiment. Adaptive execution returned 2,603 urgent images against 2,384 for the fixed plan. Those 219 substitutions explain the entire 4.38-point daily gain. Relative to the fixed plan, the improvement was 9.2% in urgent deliveries and 6.2% in weighted score.'], 44: [5, 'Figure 3. Solid bars show deliveries. The pale extension and its label show files still onboard at midnight. The full length of each bar represents captures.'], 45: ['The cost of filling the buffer'], 46: ['Greedy execution acquired 27.25 images per day, the most of any policy, but returned the fewest urgent images. Adaptive execution captured 23.57 and left only 0.78 files onboard on average. These unused captures matter because a file cannot be evicted once admitted. The oracle avoided all unused captures by knowing which contacts would fail.'], 48: ['Seed 0 illustrates a four-point difference. The first two outages leave the fixed schedule carrying four routine files after the contact in cycle 11. The adaptive schedule has already cleared its buffer. Both then take two routine images before the third failed contact.'], 49: [6, 'Figure 4. End-of-slot states for seed 0. Vertical bands mark the three lost contacts. The upper panel shows the storage constraint. The middle panel rules out a depleted battery as the cause of the missed capture.'], 50: [[['Time', 'Event', 'Fixed buffer', 'Adaptive buffer'], ['18:30', 'Third contact fails', '6 routine', '2 routine'], ['20:00', 'Urgent request appears', '6 routine, request blocked', '2 routine + 1 urgent'], ['20:06', 'Next contact starts', '4 routine after transfer', '1 routine after transfer']], [63, 145, 151, 136]], 51: ['Table 4. Times are elapsed hours and minutes at slot start. The contact row reports the queue after the six-minute transfer.'], 52: ['At 20:00 the fixed plan has no room for the urgent file. At the next contact it delivers two routine files for two points. Adaptive execution delivers one urgent and one routine file for six. Both finish with 24 deliveries, but the adaptive schedule earns 68 points against 64. The difference comes from an earlier decision to leave space available.'], 54: ['Each seed supplies fifteen uniform random draws. A contact fails when its draw falls below the selected probability. Reusing these draws across the five settings ensures that increasing the probability retains prior failures and adds new ones. The five settings therefore describe paired scenarios, not 1,000 independent days.'], 55: [7, 'Figure 5. Daily score averaged over 200 paired days at each loss probability. The gap between adaptive and fixed execution grows from zero to 8.56 points across the tested range.'], 56: ['Paired differences at 25% loss'], 57: ['7b', 'Figure 6. Distribution of the daily score gain from adaptive execution. A four-point change is one substitution of an urgent image for a routine image at unchanged throughput.'], 58: ['Adaptive execution beat the fixed plan on 109 days and tied on 91. Its mean advantage was 4.38 points, with a 95% paired bootstrap interval of 3.68 to 5.12. Against Reserve 2, the advantage fell to 1.86 points (1.48 to 2.26). The oracle scored more than the adaptive policy on only two days.'], 59: ['Intervals use the 2.5th and 97.5th percentiles of 10,000 resampled means of daily differences, with random seed 42. They describe sampling variability within this workload generator. They do not measure uncertainty about actual spacecraft performance.'], 61: ['The simulation varies one design parameter at a time using the same 200 calendars and the 25% outage setting. The battery starts full at each tested capacity. The absolute floor remains 18 Wh, so a larger battery also increases the usable energy available at the start of the day.'], 62: [8, 'Figure 7. Mean score as storage or battery capacity changes. Each panel varies one parameter around the six-file, 60 Wh case. Open circles show the perfect-information upper bound. The two vertical scales are identical.'], 63: [[['Buffer', 'Battery', 'Fixed', 'Reserve 2', 'Adaptive', 'Oracle'], ['3 files', '60 Wh', '65.87', '67.565', '70.85', '73.370'], ['6 files', '60 Wh', '70.47', '72.990', '74.85', '74.890'], ['9 files', '60 Wh', '73.77', '73.450', '74.93', '74.930'], ['6 files', '48 Wh', '69.88', '72.420', '73.48', '74.855'], ['6 files', '72 Wh', '70.47', '72.990', '74.85', '74.890']], [80, 80, 75, 95, 85, 80]], 64: ['Table 5. Mean points per day. Reserve 2 always protects two positions, so its protected fraction varies with buffer capacity.'], 65: ['Where the ideal benchmark pulls away'], 66: ['Reducing storage from six files to three lowered the adaptive score by 4.00 points. Its gap to the oracle grew from 0.04 to 2.52 points. With fewer positions, admitting the wrong file is harder to correct after an unexpected loss. Increasing capacity from six to nine improved adaptive performance by only 0.08 points but raised the fixed score by 3.30.'], 67: ['At 48 Wh the energy floor was reached in the simulation. Increasing capacity from 60 to 72 Wh produced no change in mean scores. These figures do not establish an optimum battery size. The full initial charge and daily reset remove any penalty for finishing with a lower state of charge.'], 69: ['A reserve of k positions admits a routine image only when fewer than 6 − k files are stored. Urgent images may use any free position. The rule needs the current file count, request class and energy guard. It requires no forecast of future observations. Six values of k were compared on the original 200 days.'], 70: [9, 'Figure 8. Rule selection on the original days. Protecting four positions gives the highest mean score among the tested thresholds. Protecting five reduces total deliveries from 22.79 to 18.80 per day.'], 71: ['Evaluation on new schedules'], 72: ['After selecting k = 4, a further 200 days were generated with seeds 200–399. The distribution of requests, outage probability and spacecraft parameters remained unchanged. No threshold was retuned on these days.'], 73: [[['Policy', 'Images', 'Urgent', 'Left onboard', 'Points', 'Gap to oracle'], ['Fixed', '22.60', '11.710', '4.165', '69.44', '4.80'], ['Reserve 2', '22.60', '12.415', '3.275', '72.26', '1.98'], ['Reserve 4', '22.60', '12.845', '1.545', '73.98', '0.26'], ['Adaptive', '22.60', '12.880', '0.850', '74.12', '0.12'], ['Oracle', '22.60', '12.910', '0.000', '74.24', '0.00']], [89, 70, 72, 97, 62, 105]], 74: ['Table 6. Daily means on the holdout set. The oracle gap is the difference in mean points from the perfect-information schedule.'], 75: ['On the new days the adaptive planner gained 4.68 points over fixed execution (95% interval 3.96 to 5.42). Its lead over Reserve 4 was 0.14 points (0.04 to 0.26). The policies tied on 193 days. On each of the other seven the planner delivered one more urgent image.'], 76: ['Reserve 4 recovered 97.0% of the gain over the fixed schedule, calculated as (73.98 − 69.44) / (74.12 − 69.44). This comparison tests new draws from one distribution. A change in the mission workload could change the preferred threshold.'], 78: ['The reference spacecraft had enough imaging opportunities to fill every available downlink. The scarce resource was room for the right file at the right moment. In this setting, the fixed plan lost urgent observations because it continued accepting routine work after an outage. A limit on routine admissions corrected most of that behaviour.'], 79: ['Operational interpretation'], 80: ['For this workload, Reserve 4 is a useful starting point for a flight software prototype. It delivered only seven fewer urgent files than the adaptive planner across 200 new days. The planner also avoided 139 captures over those days, a second benefit that matters if imaging is expensive. The results support testing both policies against mission-specific access histories before choosing between them.'], 81: ['Limits of the experiment'], 82: ['All requests are known in advance to the planner, all files are equal in size and all successful contacts have identical capacity. An urgent file has a higher weight but no individual deadline. The model cannot establish a response-time advantage. It omits slews, variable radio rates, correlated outages, battery degradation and the possibility of discarding routine files.'], 83: ['The daily reset is especially important. A routine file remaining at midnight might still have value the next day. A follow-up study should carry the battery and queue across several days, use propagated access windows and compare storage reservation with explicit file replacement. A second test should vary the fraction of urgent requests while keeping the selected threshold fixed.'], 84: ['Verification and reproducibility'], 85: ['Execution checks enforce capacity, energy feasibility and file conservation at every slot. The no-loss fixed and adaptive scores agree, and no policy exceeds its corresponding oracle. A separate recursive search over both file classes reproduced the oracle score on seeds 0–9 at 25% loss. The accompanying Python package includes the simulator, individual trial results, event traces and plotting scripts.'], 86: ['References'], 87: ['[1] W. J. Larson and J. R. Wertz, eds. Space Mission Analysis and Design, 3rd ed. Microcosm Press and Kluwer Academic Publishers. Sections 3.3, 11.3–11.4, 13.2, 14.4 and 16.2.', 9.5], 88: ['[2] B. Ferrari, J.-F. Cordeau, M. Delorme, M. Iori and R. Orosei. Satellite Scheduling Problems: A survey of applications in Earth and outer space observation. Computers &amp; Operations Research, 173, 106875, 2025. <link href="https://doi.org/10.1016/j.cor.2024.106875" color="#007773">doi.org/10.1016/j.cor.2024.106875</link>', 9.5], 89: ['[3] D. Tran, S. Chien, G. Rabideau and B. Cichy. Flight Software Issues in Onboard Automated Planning: Lessons Learned on EO-1. Jet Propulsion Laboratory, 2004. <link href="https://superintelligence.jpl.nasa.gov/public/documents/papers/tran-iwpss2004.pdf" color="#007773">JPL technical paper</link>', 9.5], 100: [[['Buffer capacity', 'States per slot', 'Action entries', 'Memory (KiB)'], ['3 files', '430', '103,200', '100.8'], ['6 files', '1,204', '288,960', '282.2'], ['9 files', '2,365', '567,600', '554.3']]]}
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase.pdfmetrics import stringWidth
import fitz,re
H=792
c=canvas.Canvas('typeset.pdf',pagesize=(612,H))
T='Times-Bold';R='Times-Roman';I='Times-Italic'
figs=[];toc=[];fn=tn=en=0
def center(v,t,f=T,z=12):
 c.setFont(f,z);c.drawCentredString(306,H-v,t)
def page(i):
 global y,pg
 if i>1:end()
 pg=i;y=72
 center(750,str(i),R,10)
def end():
 print(pg,round(y));c.showPage()
def head(t):
 global y
 if y>72:y+=18
 toc.append([1,t,pg]);center(y+10,t);y+=22
def sub(t):
 global y
 if y>72:y+=12
 c.setFont(T,10);c.drawString(72,H-y-9,t);y+=14
def p(t,f=R,z=10,ld=12.1,indent=15,margin=72,after=1):
 global y
 a=Paragraph(t,ParagraphStyle('a',fontName=f,fontSize=z,leading=ld,alignment=4,firstLineIndent=indent))
 h=a.wrap(612-margin*2,900)[1];a.drawOn(c,margin,H-y-h);y+=h+after
def fig(i):
 global y,fn
 fn+=1
 k,cap=data[i];cap=cap.split('. ',1)[1]
 d=fitz.open('f'+str(k)+'.pdf');w=456;h=w*d[0].rect.height/d[0].rect.width
 y+=0 if y==72 else 15;figs.append((pg,fitz.Rect(306-w/2,y,306+w/2,y+h),k));y+=h+10
 p(f'Fig. {fn}   '+cap,T,9.8,11.8,0,72,13)
def table(i,title):
 global y,tn
 tn+=1;rows=data[i][0];z=9.6
 widths=[max(stringWidth(r[k],R,z) for r in rows)+17 for k in range(len(rows[0]))]
 if sum(widths)>468:widths=[w-(sum(widths)-466)/len(widths) for w in widths]
 y+=23;center(y,'Table '+str(tn)+'     '+title,T,10);y+=11
 x0=306-sum(widths)/2
 def line(w):
  c.setLineWidth(w);c.line(x0,H-y,612-x0,H-y)
 line(.8)
 for j,row in enumerate(rows):
  y+=11;x=x0;c.setFont(R,z)
  for k,(w,t) in enumerate(zip(widths,row)):
   if stringWidth(t,R,z)>w-5: print('wide',t)
   if k==0 or i in [19,30,50]:c.drawString(x+5,H-y,t)
   else:c.drawCentredString(x+w/2,H-y,t)
   x+=w
  y+=5
  if not j:line(.45)
 line(.8);y+=13
def eq(t):
 global y,en
 en+=1;y+=19;center(y,t,I,11);c.setFont(R,10);c.drawRightString(540,H-y,'('+str(en)+')');y+=12
def body(*indices):
 for i in indices:p(data[i][0])
page(1)
center(84,'Autonomous Satellite Task Scheduling under',T,17.22)
center(106,'Power and Storage Constraints',T,17.22)
center(142,'Danillo Krüppel',R,10);center(155,'Space Systems Engineer, AiShed Consulting',I,10)
y=172
p(data[5][0],T,10.06,12,15,108,5)
head('I. Introduction')
body(11,12)
p('Consider an Earth observation satellite that expects to empty two storage positions at its next pass. It accepts two routine images in anticipation of that downlink. If the ground station becomes unavailable, the images remain onboard. At the next urgent request, changing the transmission order alone cannot help if the spacecraft has nowhere to store the new file.')
body(8)
p('The experiment separates these effects by comparing two executions of the same nominal plan. One follows the original command sequence. The other selects its next action from the actual battery and buffer state. A third approach protects a fixed amount of storage for urgent requests. All three give urgent files priority during transmission.')
head('II. Mission and Scenario Definition')
sub('A. Daily Observation Schedule')
body(14)
page(2)
fig(15)
body(16)
sub('B. Imaging and Downlink Opportunities')
body(18)
p('Contact loss is revealed at the start of the assigned slot. A failed transfer consumes only background energy. The scheduler can adjust its next capture as soon as the failure is known.')
table(19,'Reference spacecraft and mission parameters.')
p('The energy increments in Table 1 include background demand. The model uses file counts without specifying a radio rate.')
sub('C. Contact Loss Model')
p('At a loss probability of 0.25, the expected 11.25 working passes can return at most 22.5 of the 45 requests per day on average.')
page(3)
head('III. Mathematical Formulation')
sub('A. Energy Balance')
p('Stored energy E(t) changes over one slot according to')
eq(data[22][0])
body(23,24)
sub('B. Buffer Occupancy')
p('Let r(t) and u(t) be the routine and urgent file counts. If c(t) files are captured and d(t) files transmitted, total occupancy q evolves according to')
eq('q(t + 1) = q(t) + c(t) − d(t),      0 ≤ q(t + 1) ≤ C')
p('The capacity C limits occupancy. An urgent request cannot displace a stored file.')
sub('C. Delivery Objective')
p('Equation (3) separates total throughput from priority selection.')
eq(data[26][0])
body(27)
head('IV. Scheduling Methods')
sub('A. Policy Definitions')
body(29)
table(30,'Capture and transmission decisions for the five reference policies.')
p('Every policy obeys the same battery and storage limits. The oracle receives the complete outage history before planning and supplies an upper bound on the achievable daily score.')
page(4)
sub('B. Backward Dynamic Programming')
body(33)
eq(data[34][0])
body(35)
p('The solver compares idle with a feasible capture or with sending one or two files during a contact. It stores the best action and moves backwards one slot.')
sub('C. Execution and Memory Requirements')
body(37,38)
p('The buffer size determines how many distinct compositions the planner must represent. At a fixed occupancy q there are q + 1 possible allocations between urgent and routine files. Summing from zero to C gives the number of states per slot for a battery with B − 18 usable integer watt-hours.')
eq('N = (B − 18 + 1) (C + 1) (C + 2) / 2')
table(100,'Nominal policy size with a 60 Wh battery and 240 slots.')
p('A storage rule compares the current occupancy with a threshold and avoids storing this policy table.')
head('V. Verification and Experimental Design')
sub('A. Numerical Checks')
body(85)
p('The recursive check enumerates possible transfers of routine and urgent files separately. The production solver instead sends urgent files first for a specified transfer count. Agreement checks the effect of this simplification for the ten cases tested.')
sub('B. Paired Trials')
p('For each of 200 days, policies share identical starting conditions and events. Daily score differences are averaged across days. Another 200 schedules are reserved for evaluation.')
page(5)
head('VI. Results and Discussion')
sub('A. Delivery Performance')
body(40)
table(41,'Mean daily performance at 25% contact loss over 200 simulated days.')
p('The last column gives the mean daily minimum battery energy in Wh.')
body(43)
fig(44)
sub('B. Storage Utilisation')
body(46)
p('The queue balance confirms Fig. 2. Adaptive execution left 23.57 − 22.79 = 0.78 files onboard per day. Fixed execution left 26.90 − 22.79 = 4.11.')
sub('C. Battery Margin')
p('The lowest energy across reference trials was 24 Wh for Greedy and 27 Wh for Adaptive. Both exceeded the 18 Wh floor. The daily reset precludes sizing a battery for continuous operation from these results.')
page(6)
sub('D. Recovery after a Missed Contact')
body(48)
fig(49)
table(50,'Buffer contents around the third lost contact on the example day.')
p('Times in Table 5 are elapsed hours and minutes at slot start. The last row gives occupancy after completion of the six-minute transfer. At the third outage the fixed schedule has six routine files in memory, while the adaptive schedule has two.')
body(52)
p('At the end of the urgent observation slot the fixed spacecraft still has 51 Wh available. Its inability to collect the image follows directly from the six-file limit. Allowing a routine file to be discarded would change the decision at this point. The case therefore depends on the assumption that previously accepted files must remain onboard until downlink.')
page(7)
sub('E. Sensitivity to Ground Contact Loss')
body(54)
fig(55)
p('At zero contact loss the fixed and adaptive schedules follow the same trajectory and score 84.10 points per day. At 55% loss they score 44.86 and 53.42 respectively. Although feedback recovers part of the lost value, declining downlink capacity lowers the absolute score of every policy.')
sub('F. Paired Differences at 25% Contact Loss')
fig(57)
body(58,59)
page(8)
sub('G. Sensitivity to Buffer and Battery Capacity')
body(61)
fig(62)
table(63,'Mean delivery score for changes in storage and battery capacity.')
p('Reserve 2 always protects two positions. These positions account for two thirds of the smallest buffer and just over one fifth of the largest. The comparison therefore measures how the same rule behaves when capacity changes.')
body(66,67)
sub('H. Implications for Spacecraft Sizing')
p('With nine storage positions, fixed execution scored 73.77 points. With six positions, adaptive execution scored 74.85. The smaller buffer therefore delivered a slightly higher score when paired with feedback. This comparison concerns the capacity allocated to the image queue. It does not quantify the mass, cost or power associated with physical memory.')
page(9)
head('VII. Storage Reservation and Independent Evaluation')
sub('A. Selection of the Reservation Threshold')
body(69)
fig(70)
p('At k = 4, a routine image can enter the queue only when zero or one file is present. This leaves room for later urgent requests while allowing the spacecraft to accumulate two routine files for the next contact. At k = 5, a second routine file cannot enter the queue even when a two-file pass is imminent.')
sub('B. Evaluation on Independent Schedules')
body(72)
table(73,'Daily means for the 200 independent evaluation schedules.')
body(75,76)
page(10)
fig(6)
head('VIII. Operational Implications and Limitations')
body(80,82,83)
head('IX. Conclusions')
body(78)
p('On 200 independent days, adaptive execution delivered 2,576 urgent observations compared with 2,342 for fixed execution. Reserving four of six buffer positions delivered 2,569. All three policies returned 4,520 images. Under the assumed workload, a simple storage limit therefore retained most of the benefit of adapting the complete schedule.')
head('References')
for j in [87,88,89]:p(data[j][0].replace('#007773','#000000'),R,9.4,11.3,0,72,4)
end();c.save()
doc=fitz.open('typeset.pdf')
for j,box,i in figs:doc[j-1].show_pdf_page(box,fitz.open('f'+str(i)+'.pdf'),0)
doc.set_toc(toc)
doc.set_metadata({'title':'Autonomous Satellite Task Scheduling under Power and Storage Constraints','author':'Danillo Krüppel'})
doc.save('Autonomous-Satellite-Task-Scheduling-Formatted.pdf',garbage=4,deflate=True)
