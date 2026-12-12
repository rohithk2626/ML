% Queries: ?- parent(rajesh,X). ?- grandparent(X,vikram). ?- sibling(arun,meena).
male(rajesh). male(arun). male(vikram).
female(sita). female(meena). female(kavya).
parent(rajesh,arun). parent(sita,arun). parent(rajesh,meena).
parent(sita,meena). parent(arun,vikram). parent(meena,kavya).
father(F,C):-male(F),parent(F,C).
mother(M,C):-female(M),parent(M,C).
child(C,P):-parent(P,C).
grandparent(G,C):-parent(G,P),parent(P,C).
sibling(X,Y):-parent(P,X),parent(P,Y),X\=Y.
