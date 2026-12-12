% Queries: ?- student(anu). ?- studies(anu,S). ?- eligible_for_exam(anu).
student(anu). student(rahul). student(priya).
studies(anu,ai). studies(rahul,ml). studies(priya,data_science).
attends_regularly(anu). attends_regularly(priya).
eligible_for_exam(S) :- student(S), attends_regularly(S).
