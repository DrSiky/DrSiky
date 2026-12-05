"""Atlas v4.2 · fuentes de las ocho láminas del mundo vivido del espectro (cap. 1, tras los temperamentos): tiempo vivido en la manía,
cuerpo y temple, el otro y el yo, typus melancholicus, estados mixtos y matriz de estatuto (P909–P922, L18–L25).

Metadatos de las claves P verificados en PubMed el 5-dic-2026 (título, autores, revista, DOI y PMID). Los capítulos del Oxford Handbook
of Phenomenological Psychopathology (L22–L24) se leyeron en el texto completo, con la paginación impresa que trae; el artículo de
Fernandez (L25) no está indexado en PubMed y se leyó en el texto completo. Las obras de Minkowski y Binswanger (L18–L20) se exponen a
partir de la reconstrucción de P909, que da sus páginas.
Formato: (clave, título, autores, cita, DOI, PMID).
"""

REFS94 = [
    # tiempo vivido en la manía
    ('P909', 'Manic temporality.', 'W Martin, T Gergel, G S Owen', 'Philos Psychol. 2019;32(1):72-97.',
     '10.1080/09515089.2018.1502873', '30416391'),
    ('P910', 'Varieties of temporal experience in depression.', 'M Ratcliffe', 'J Med Philos. 2012;37(2):114-38.',
     '10.1093/jmp/jhs010', '22474140'),
    ('P911', 'Taking subjectivity seriously: towards a unification of phenomenology, psychiatry, and neuroscience.',
     'E J Kyzar, G H Denfield', 'Mol Psychiatry. 2023;28(1):10-16.', '10.1038/s41380-022-01891-2', '36460728'),
    ('P912', 'Can disorders of subjective time inform the differential diagnosis of psychiatric disorders? A transdiagnostic '
     'taxonomy of time.', 'L Kent, B Nelson, G Northoff', 'Early Interv Psychiatry. 2023;17(3):231-243.', '10.1111/eip.13333',
     '36935204'),
    # el otro, el yo y el delirio
    ('P913', '"I actually don\'t know who I am": the impact of bipolar disorder on the development of self.',
     'M L Inder, M T Crowe, S Moor et al.', 'Psychiatry. 2008;71(2):123-33.', '10.1521/psyc.2008.71.2.123', '18573034'),
    ('P914', 'Delusions: Concept, Structure, and Clinical Boundaries.', 'J Nordgaard, M G Henriksen',
     'Psychiatr Clin North Am. 2026;49(4):655-667.', '10.1016/j.psc.2026.02.003', '42914488'),
    # typus melancholicus
    ('P915', '[Endogenicity as the cause of melancholia and of typus melancholicus]. Artículo en alemán, sin resumen.', 'H Tellenbach',
     'Folia Psychiatr Neurol Jpn. 1967;21(4):241-9.', '', '5632089'),
    ('P916', '[Critical remarks on Tellenbach\'s concept of "typus melancholicus"]. Artículo en alemán, sin resumen.', 'J Glatzel',
     'Arch Psychiatr Nervenkr. 1974;219(2):197-206.', '', '4848402'),
    # cronometría en manía y depresión
    ('P917', 'Time experience and time judgment in major depression, mania and healthy subjects. A controlled study of 93 subjects.',
     'T Bschor, M Ising, M Bauer et al.', 'Acta Psychiatr Scand. 2004;109(3):222-9.', '10.1046/j.0001-690x.2003.00244.x', '14984395'),
    ('P918', 'Evaluation of time memory in acutely depressed patients, manic patients, and healthy controls using a time reproduction '
     'task.', 'R Mahlberg, T Kienast, T Bschor, M Adli', 'Eur Psychiatry. 2008;23(6):430-3.', '10.1016/j.eurpsy.2007.07.001',
     '18515048'),
    # typus melancholicus: estudios empíricos
    ('P919', 'Exploring the margins of the bipolar spectrum: temperamental features of the typus melancholicus.',
     'G Stanghellini, A Raballo', 'J Affect Disord. 2007;100(1-3):13-21.', '10.1016/j.jad.2006.09.039', '17223199'),
    ('P920', 'Typus melancholicus is not the premorbid personality trait of unipolar (endogenous) depression.',
     'T Furukawa, M Nakanishi, T Hamanaka', 'Psychiatry Clin Neurosci. 1997;51(4):197-202.',
     '10.1111/j.1440-1819.1997.tb02582.x', '9316163'),
    # estados mixtos
    ('P921', 'Towards a reconceptualization of mixed states, based on an emotional-reactivity dimensional model.',
     'C Henry, K M\'Baïlara, A Desage et al.', 'J Affect Disord. 2007;101(1-3):35-41.', '10.1016/j.jad.2006.10.027', '17240456'),
    ('P922', 'Typus melancholicus: personality structure and the characteristics of major unipolar depressive episode.',
     'G Stanghellini, M Bertelli, A Raballo', 'J Affect Disord. 2006;93(1-3):159-67.', '10.1016/j.jad.2006.03.005', '16650481'),
    # libros y capítulos
    ('L18', 'Le temps vécu. Études phénoménologiques et psychopathologiques.', 'E Minkowski.',
     'Paris: d\'Artrey; 1933. Trad. inglesa: Lived Time, trad. N Metzel. Evanston: Northwestern University Press; 1970. '
     'Contenido citado a través de P909.', '', ''),
    ('L19', 'Über Ideenflucht.', 'L Binswanger.', 'Zürich: Orell Füssli; 1933. Contenido citado a través de P909.', '', ''),
    ('L20', 'Melancholie und Manie. Phänomenologische Studien.', 'L Binswanger.',
     'Pfullingen: Neske; 1960. Contenido citado a través de P909, que da sus páginas.', '', ''),
    ('L21', 'Temporality and psychopathology.', 'T Fuchs.', 'Phenomenol Cogn Sci. 2013;12(1):75-104. Revista filosófica, sin '
     'registro en PubMed.', '10.1007/s11097-010-9189-4', ''),
    ('L22', 'The life-world of persons with mood disorders.', 'T Fuchs.',
     'En: G Stanghellini, M Broome, A Raballo, A V Fernandez, P Fusar-Poli, R Rosfort (eds.). The Oxford Handbook of '
     'Phenomenological Psychopathology. Oxford: Oxford University Press; 2019. págs. 617-633.',
     '10.1093/oxfordhb/9780198803157.013.64', ''),
    ('L23', 'Affective temperaments.', 'A Raballo, L Pelizza.',
     'En: The Oxford Handbook of Phenomenological Psychopathology (véase L22). Oxford: Oxford University Press; 2019. '
     'Capítulo desde la pág. 803.', '10.1093/oxfordhb/9780198803157.013.76', ''),
    ('L24', 'Delusion and mood disorders.', 'O Doerr-Zegers.',
     'En: The Oxford Handbook of Phenomenological Psychopathology (véase L22). Oxford: Oxford University Press; 2019. '
     'Capítulo desde la pág. 753.', '10.1093/oxfordhb/9780198803157.013.73', ''),
    ('L25', 'Reconsidering the affective dimension of depression and mania: towards a phenomenological dissolution of the paradox '
     'of mixed states.', 'A V Fernandez.', 'J Psychopathol. 2014;20:414-422. Sin registro en PubMed.', '', ''),
]
