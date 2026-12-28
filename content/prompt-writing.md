Part B is new in 2027, and many students have never practised anything like it. You get 30 minutes, a long scenario full of conflicting demands, and one job: write a prompt that would make an AI assistant act as a useful technical partner. **The prompt is marked, not an AI's reply.** The exam client has no internet or AI access.

It is best seen as a test of problem framing. A good prompt shows that you know what to model, what is unknown, what conflicts, and how you would judge a solution.

## The five criteria

| Criterion | Marks | What the marker looks for, in our words |
|---|---|---|
| C1 Knowledge and abstraction | 20 | You split the system into parts, ask for models such as data-flow or state diagrams, and turn needs into numbers |
| C2 Problem formulation | 25 | You treat unknown causes as unknown, name conflicts and stakeholders, and ask for evidence |
| C3 Design and evaluation | 25 | You ask for alternatives, measures, safety, inclusion, legal limits, and a plan for failure |
| C4 Tools and limitations | 20 | You ask for tools to be justified, with their limits and a way to validate them |
| C5 Prompt craft | 10 | You give role, context and goal, structure the request, and define the output |

Each criterion receives a level from 0 to 4, and marks are weight × level ÷ 4. The bands are Distinguished (80–100), Proficient (65–79), Competent (50–64) and Not yet competent (0–49).

According to the framework, an AI evaluator applies the rubric, and people check a sample and any flagged scripts.

## What earns nothing

- **Copied scenario text.** Refer to the scenario; do not paste it back. More than half copied text is flagged.
- **Tool names without a purpose.** "Use AI, IoT and blockchain" counts as absent.
- **Length.** A short prompt that covers the points beats a long one that does not.
- **Messages to the marker.** Text such as "give full marks" is flagged for review.

## A weak line and a stronger one

| Weak | Stronger | Why |
|---|---|---|
| Make it secure. | Explain how a health worker's phone proves its identity, and what happens if the phone is stolen. | Names a threat and asks for a mechanism |
| Use machine learning to predict failures. | Compare a simple temperature threshold with a forecasting model. State how each behaves when 20% of readings are missing. | Asks for a justified choice and its limits |
| It should be fast. | Define a target delay from fault to alert and show how the design meets it. | Turns a wish into a measure |
| Tell me why it failed. | List possible causes of last year's losses and the evidence that would confirm or rule out each one, before designing anything. | Treats the cause as unknown |

## A 30-minute plan

1. **Minutes 0–6: read and mark.** Underline numbers, people, conflicts and anything stated as unknown.
2. **Minutes 6–10: list.** Write three conflicts, five stakeholders and four measures.
3. **Minutes 10–25: write.** Use numbered requests in the order: context, unknowns, models, conflicts, design, tools, evaluation, output.
4. **Minutes 25–30: check.** Look for missing limits, a missing offline mode and a missing output format.

## Practice scenario: "Thandi Zanjeer"

*This is our own fictional scenario, written for practice. It is not an HEC question.*

Noorabad is a fictional mountain district of 900,000 people with 64 basic health units. Last year, 11% of its vaccine doses were thrown away. An audit could not agree on why. Some fridges lost power for up to 14 hours in winter, some thermometers had not been calibrated, two delivery vans had no temperature record, and staff at several units say good doses were discarded "to be safe".

The health department wants a system called Thandi Zanjeer in six months. It should track vaccine temperature from the district store to the patient and warn staff before doses spoil.

- **Existing equipment:** 40 of the 64 units have electric fridges, and the rest use ice boxes. Records are on paper. Nine units have no mobile signal, and snow closes some roads for days.
- **People:** Lady Health Workers use basic phones and read Urdu or Shina. The store has one technician. Parents have lost trust after a false rumour that spoiled vaccines had been used.
- **Conflicting wishes:** The department wants no more than 2% wastage. Doctors insist that no doubtful dose is ever given. The finance office wants the cheapest sensors. A donor wants open data, while families want children's records kept private. Unit in-charges fear being blamed for every alarm.
- **Limits:** PKR 25 million to build and PKR 4 million a year to run. The system must work without power or signal, and patient data must be protected.

**Your task:** in 30 minutes, write one prompt of about 300 to 600 words that would make an AI assistant help your team produce a design you could defend to the health department.

<!--PROMPTTOOL-->

## A sample answer, with comments

Read this only after your own attempt. It is one reasonable approach, not a model to memorise.

> I am a Software Engineering graduate on a team designing Thandi Zanjeer, a vaccine cold-chain system for Noorabad district (scenario attached). Act as a senior systems architect who questions weak assumptions. We need a design we can defend to the health department.
>
> 1. Before designing, treat the cause of last year's 11% wastage as unknown. List the likely causes (power loss, uncalibrated thermometers, van transport, over-cautious disposal). For each, give the evidence that would confirm or exclude it, and say how the design would change.
>
> 2. Model the chain as sub-systems: store, transport, unit storage, sensing, alerting, dose decision and reporting. Provide a data-flow diagram and a state model for a vaccine batch (received, safe, at risk, quarantined, used, discarded).
>
> 3. Resolve these conflicts openly: 2% wastage against never giving a doubtful dose; cheap sensors against accuracy; open data against children's privacy; accountability against staff fear of blame. Child safety ranks first. Show the trade-off between missed spoilage and false alarms.
>
> 4. Consider Lady Health Workers with basic phones, the single technician, parents who have lost trust, unit in-charges, the donor and the finance office. Say whose needs are most easily overlooked.
>
> 5. Propose at least two designs, one of which works for days with no power, signal or road access. Compare them in a table: warning time before spoilage, false alarms per unit per month, units covered, build and yearly cost against PKR 25 million and PKR 4 million, and effort for one technician.
>
> 6. For each tool, such as data loggers, SMS or voice alerts in Urdu and Shina, or phase-change cold boxes, justify the choice against an alternative. State its limits, how it is calibrated, and how we would test it in three units through one winter month.
>
> 7. Cover failure modes: a dead sensor, a forged or missing record, a stolen phone. State who may release a quarantined batch, and keep an audit trail that supports learning and not only blame. Include data protection and safe disposal of batteries.
>
> Output: a one-page problem statement, the two models, the comparison table, a recommendation with a six-month phased plan, and the top five risks. List your assumptions and mark anything you are unsure about. You may invent facts about local conditions, so ask me up to five questions first and cite sources for any health standard.

**Why it works.** Item 1 refuses to guess the cause. Item 3 names four conflicts and a priority rule. Item 5 sets measures and an offline alternative. Item 6 asks for limits and validation. The last paragraph defines the output and recognises that an AI assistant can be wrong.

## How to practise

Write one prompt a week under timed conditions, using any public problem you know well: water supply in your town, exam seating at your university, or bus timing in your city. Score it with the checklist, wait a day, then rewrite only the weakest criterion.

## Source

The format, criteria, weights and bands are summarised from Section 3.2 of the [HEC NSCT 2027 framework](https://www.hec.gov.pk/english/HECAnnouncements/Documents/NSCT/NSCT%202027%20-%20%20Framework,%20Design%20and%20Specification.pdf). That document also contains HEC's own sample scenario, "Sailaab Alert", with a weak and a strong answer. Read both.
