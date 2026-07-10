use healthcare;

select * from diagnoses;
select * from outcomes;
select * from patients;
select * from labs;

---retrieve Detailed Patient Lab History!!
select p.patientid,p.name,d.diagnosisname,l.testname,l.result,l.normalrange 
from patients p
join diagnoses d on p.diagnosisid=d.DiagnosisID
join outcomes o on p.outcomeid=o.OutcomeID
join labs l on p.patientid=l.PatientID
order by p.patientid,l.testname;

--average lab results by diagnosis;

select d.diagnosisname, l.testname,avg(l.result) as avgResult
from patients p
join diagnoses d on p.DiagnosisID=d.DiagnosisID
join labs l on p.PatientID=l.PatientID
group by DiagnosisName, l.TestName;


-- count of abnormal records in labs

select p.patientid, p.name, count(*) as AbnormalCount
from patients p
join labs l on p.patientid=l.patientid
where (l.TestName= 'Blood Sugar' and (l.result >120)) or
(l.TestName='Hemoglobin' and l.result<13)
group by p.PatientID, p.name
order by AbnormalCount desc;


--diagnose highest treatment cost

select d.diagnosisname, sum(p.treatmentcost) as TotalCost, count(p.PatientID)
from patients p
join diagnoses d on p.DiagnosisID=d.DiagnosisID
group by d.DiagnosisName
order by TotalCost Desc;

--patients at risk
select p.name, p.age, p.gender,d.diagnosisname,o.outcomename 
from patients p
join diagnoses d on p.diagnosisid=d.diagnosisid
join outcomes o on p.OutcomeID=o.OutcomeID
where p.OutcomeID!=1
order by name;

--lab Trends over time for a specific patient

select l.testname, l.result,l.NormalRange, p.admissiondate
from labs l
join patients p on l.patientid=p.patientid
where p.patientid=11
order by p.AdmissionDate;


--distribution of outcomes by diagnoses


select d.diagnosisname, o.outcomename,count(*) as outcomecount
from patients p
join diagnoses d on p.DiagnosisID=d.DiagnosisID
join outcomes o on o.OutcomeID=p.OutcomeID
group by d.DiagnosisName,o.outcomename
order by d.DiagnosisName,o.outcomename desc;


/*===========================================================
Clinical Insights
===========================================================*/