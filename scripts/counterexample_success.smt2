; Q-CoTrust RQ2, fixed-visibility robot example (not a stochastic stock average).
; Can a higher chance of meeting fail to pay for the added resources?
; v is visibility, B is value plus avoided loss, fee is total incremental cost.
(set-logic QF_LRA)
(declare-const v Real)
(assert (and (<= 0 v) (<= v 1)))
(define-fun B () Real (/ 41.0 10.0))
(define-fun fee () Real (/ 17.0 200.0))
(define-fun classical () Real (/ 5.0 9.0))
(define-fun quantum () Real (+ (/ 1.0 3.0) (/ v 4.0)))
(define-fun margin () Real (- (* B (- quantum classical)) fee))
(define-fun counterexample () Bool (and (> quantum classical) (<= margin 0)))
; Does any visibility disagree with the proposed counterexample interval?
(push)
(assert (xor counterexample
             (and (< (/ 8.0 9.0) v) (<= v (/ 1793.0 1845.0)))))
(check-sat)
(pop)
; Inspect one rational witness at 96% visibility.
(assert (= v (/ 24.0 25.0)))
(assert counterexample)
(check-sat)
(get-value (v classical quantum fee margin))
