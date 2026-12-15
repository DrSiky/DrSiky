"""Atlas v5.16 · fármacos sin indicación en el TB y antiinflamatorios añadidos en la depresión bipolar (P1382–P1397, N79).

Fichas P verificadas en PubMed el 15-dic-2026 (PMID, DOI, volumen y páginas); se citan por su resumen. N79 reúne las
fichas técnicas españolas consultadas en CIMA el mismo día (sección 4.1 y, en Valdoxan, 4.4).
Formato: (clave, título, autores, cita, DOI, PMID).
"""

REFS171 = [
    ('P1382', 'Anti-inflammatory agents in the treatment of bipolar depression: a systematic review and meta-analysis.',
     'J D Rosenblat, R Kakar, M Berk, L V Kessing, M Vinberg, B T Baune, R B Mansur, E Brietzke, B I Goldstein, R S McIntyre',
     'Bipolar Disord. 2016;18(2):89-101.', '10.1111/bdi.12373', '26990051'),
    ('P1383', 'Comparative efficacy, acceptability, and tolerability of adjunctive anti-inflammatory agents on bipolar disorder: '
              'A systemic review and network meta-analysis.',
     'H Xu, Y Du, Q Wang, L Chen, J Huang, Y Liu, C Zhou, B Du',
     'Asian J Psychiatr. 2023;80:103394.', '10.1016/j.ajp.2022.103394', '36525766'),
    ('P1384', 'N-acetyl cysteine for depressive symptoms in bipolar disorder: a double-blind randomized placebo-controlled trial.',
     'M Berk, D L Copolov, O Dean, K Lu, S Jeavons, I Schapkaitz, M Anderson-Hunt, A I Bush',
     'Biol Psychiatry. 2008;64(6):468-75.', '10.1016/j.biopsych.2008.04.022', '18534556'),
    ('P1385', 'The efficacy of adjunctive N-acetylcysteine in acute bipolar depression: A randomized placebo-controlled study.',
     'P K Ellegaard, R W Licht, R E Nielsen, O M Dean, M Berk, H E Poulsen, M Mohebbi, C T Nielsen',
     'J Affect Disord. 2019;245:1043-1051.', '10.1016/j.jad.2018.10.083', '30699846'),
    ('P1386', 'Minocycline and celecoxib as adjunctive treatments for bipolar depression: a multicentre, factorial design '
              'randomised controlled trial.',
     'M I Husain, I B Chaudhry, A B Khoso, M O Husain, J Hodsoll, M A Ansari, H A Naqvi, F A Minhas, A F Carvalho, J H Meyer, '
     'B Deakin, B H Mulsant, N Husain, A H Young',
     'Lancet Psychiatry. 2020;7(6):515-527.', '10.1016/S2215-0366(20)30138-3', '32445690'),
    ('P1387', 'Treatment of bipolar depression with minocycline and/or aspirin: an adaptive, 2×2 double-blind, randomized, '
              'placebo-controlled, phase IIA clinical trial.',
     'J B Savitz, T K Teague, M Misaki, M Macaluso, B E Wurfel, M Meyer, D Drevets, W Yates et al.',
     'Transl Psychiatry. 2018;8(1):27.', '10.1038/s41398-017-0073-7', '29362444'),
    ('P1388', 'Pioglitazone adjunctive therapy for depressive episode of bipolar disorder: a randomized, double-blind, '
              'placebo-controlled trial.',
     'A Zeinoddini, M Sorayani, E Hassanzadeh, M Arbabi, M Farokhnia, S Salimi, A Ghaleiha, S Akhondzadeh',
     'Depress Anxiety. 2015;32(3):167-73.', '10.1002/da.22340', '25620378'),
    ('P1389', 'Double-blind, placebo-controlled trial of pioglitazone for bipolar depression.',
     'A Aftab, D E Kemp, S J Ganocy, M Schinagle, C Conroy, B Brownrigg, N D\'Arcangelo, T Goto et al.',
     'J Affect Disord. 2019;245:957-964.', '10.1016/j.jad.2018.11.090', '30699881'),
    ('P1390', 'Omega-3 for bipolar disorder: meta-analyses of use in mania and bipolar depression.',
     'J Sarris, D Mischoulon, I Schweitzer',
     'J Clin Psychiatry. 2012;73(1):81-6.', '10.4088/JCP.10r06710', '21903025'),
    ('P1391', 'Agomelatine or placebo as adjunctive therapy to a mood stabiliser in bipolar I depression: randomised '
              'double-blind placebo-controlled trial.',
     'L N Yatham, E Vieta, G M Goodwin, M Bourin, C de Bodinat, J Laredo, J Calabrese; Agomelatine Study Group',
     'Br J Psychiatry. 2016;208(1):78-86.', '10.1192/bjp.bp.114.147587', '25999335'),
    ('P1392', 'Agomelatine adjunctive therapy for acute bipolar depression: preliminary open data.',
     'J R Calabrese, J D Guelfi, C Perdrizet-Chevallier; Agomelatine Bipolar Study Group',
     'Bipolar Disord. 2007;9(6):628-35.', '10.1111/j.1399-5618.2007.00507.x', '17845278'),
    ('P1393', 'Moclobemide vs. imipramine in bipolar depression: a multicentre double-blind clinical trial.',
     'T Silverstone',
     'Acta Psychiatr Scand. 2001;104(2):104-9.', '10.1034/j.1600-0447.2001.00240.x', '11473503'),
    ('P1394', 'Adjunctive tianeptine treatment for bipolar disorder: A 24-week randomized, placebo-controlled, maintenance trial.',
     'M Kauer-Sant\'Anna, B N Frey, A Fijtman, A C Loredo-Souza, A A Dargél, … P V Magalhães, F Kapczinski',
     'J Psychopharmacol. 2019;33(4):502-510.', '10.1177/0269881119826602', '30835152'),
    ('P1395', 'Mianserin in the prophylactic treatment of bipolar affective illness.',
     'A Coppen, K Ghose, V A Rao, M Peet',
     'Int Pharmacopsychiatry. 1977;12(2):95-9.', '10.1159/000468293', '893030'),
    ('P1396', 'Amisulpride plus valproate vs haloperidol plus valproate in the treatment of acute mania of bipolar I patients: '
              'a multicenter, open-label, randomized, comparative trial.',
     'P Thomas, E Vieta; SOLMANIA study group',
     'Neuropsychiatr Dis Treat. 2008;4(3):675-86.', '10.2147/ndt.s3135', '18830442'),
    ('P1397', 'A Randomized, Double-blind, Placebo-controlled Proof-of-Concept Trial to Evaluate the Efficacy and Safety of '
              'Non-racemic Amisulpride (SEP-4199) for the Treatment of Bipolar I Depression.',
     'A Loebel, K S Koblan, J Tsai, L Deng, M Fava, J Kent, S C Hopkins',
     'J Affect Disord. 2022;296:549-558.', '10.1016/j.jad.2021.09.109', '34614447'),
    ('P1398', 'An open-label study of amisulpride in the treatment of mania.',
     'E Vieta, S Ros, J M Goikolea, A Benabarre, E Popova, M Comes, J Capapey, J Sánchez-Moreno',
     'J Clin Psychiatry. 2005;66(5):575-8.', '10.4088/jcp.v66n0505', '15889942'),
    ('P1399', 'A double-blind study of L-sulpiride versus amitriptyline in lithium-maintained bipolar depressives.',
     'A Bocchetta, F Bernardi, C Burrai, M Pedditzi, M Del Zompo',
     'Acta Psychiatr Scand. 1993;88(6):434-9.', '10.1111/j.1600-0447.1993.tb03487.x', '8310852'),
    ('P1400', 'Sulpiride treatment of acute mania with a comparison of the effects on plasma hormone concentrations of lithium '
              'and sulpiride treatment.',
     'J E Christie, L J Whalley, R Hunter, J Bennie, G Fink',
     'J Affect Disord. 1989;16(2-3):115-20.', '10.1016/0165-0327(89)90064-5', '2522110'),
    ('N79', 'Fichas técnicas españolas, sección 4.1 (indicaciones): Valdoxan (agomelatina; también 4.4), Manerix (moclobemida), '
            'Zinosal (tianeptina), Lantanon (mianserina), Irenor (reboxetina), Amisulprida Normon, Dogmatil Fuerte (sulpirida), '
            'Levogastrol (levosulpirida) y Serdolect (sertindol).',
     'Agencia Española de Medicamentos y Productos Sanitarios (CIMA).',
     'Reg. 08499003, 59169, 78980, 54407, 63157, 69796, 48558, 63715 y 61584; textos de 2019 a 2025. Consultadas el 15-dic-2026.',
     'cima.aemps.es', ''),
]
