L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-23', 'Advanced', r'''
<p>You are learning a board game, and nobody tells you which moves are good. You only find out at the very end whether you won or lost, perhaps 60 moves later. Which of those 60 moves deserves the credit? And should you keep playing the opening that has worked so far, or try a new one that might be better? Supervised learning never faces these questions, because every example comes with the right answer. <b>Reinforcement learning (RL)</b> is learning from consequences alone: an agent acts, the world responds with rewards, and the agent must work out which actions led to good outcomes. The same ideas trained programs that beat world champions at Go, control robots and industrial systems, and shape how language models behave. This lesson builds RL from one equation, the Bellman equation, that turns "credit for the distant future" into a local, learnable quantity.</p>

<h2>Core ideas</h2>
<p>In RL an <b>agent</b> interacts with an <b>environment</b> in a loop: it observes a state, chooses an action, and receives a reward and a new state. The agent's goal is to choose actions that make the total reward over time as large as possible.</p>

<h3>1. The formal setting: Markov decision processes</h3>
<p>A <b>Markov decision process (MDP)</b> has states $s$, actions $a$, transition probabilities $P(s'\mid s,a)$ of landing in $s'$ after taking $a$ in $s$, and a reward $r$ for each transition. "Markov" means the next state depends only on the current state and action, not on the history, as in a Markov chain. The agent's behaviour is a <b>policy</b> $\pi(a\mid s)$, the probability of choosing action $a$ in state $s$.</p>
<p>Three things make this harder than supervised learning. There are no labels saying which action was correct. Rewards may arrive long after the actions that caused them (the <b>credit assignment</b> problem). And the agent's own choices determine what data it sees, so it must balance <b>exploitation</b> (doing what seems best) with <b>exploration</b> (trying things to learn more).</p>

<h3>2. The return and why we discount</h3>
<p>The quantity to maximise is the <b>return</b>, the sum of future rewards, usually discounted by a factor $\gamma$ between 0 and 1:</p>
$$G_t=r_{t+1}+\gamma r_{t+2}+\gamma^2r_{t+3}+\dots=\sum_{k=0}^\infty\gamma^kr_{t+k+1}.$$
<p>Why discount? Mathematically, it keeps infinite sums finite: a reward of 1 forever gives the geometric series $1+\gamma+\gamma^2+\dots=1/(1-\gamma)$, which is 10 for $\gamma=0.9$. Practically, it expresses a preference for sooner rewards and reflects uncertainty about the distant future. A useful rule of thumb is that $1/(1-\gamma)$ is the <b>effective horizon</b>: with $\gamma=0.99$ the agent cares about roughly the next 100 steps.</p>

<h3>3. Value functions and the Bellman equation</h3>
<p>Define the <b>value</b> of a state under policy $\pi$, $V^\pi(s)$, as the expected return starting from $s$ and following $\pi$. Similarly the <b>action value</b> $Q^\pi(s,a)$ is the expected return from taking action $a$ in $s$ and following $\pi$ afterwards. If we knew $Q$, acting well would be easy: pick the action with the largest $Q$.</p>
<p>The key observation is that the return has a recursive structure. Pull out the first term:</p>
$$G_t=r_{t+1}+\gamma\left(r_{t+2}+\gamma r_{t+3}+\dots\right)=r_{t+1}+\gamma G_{t+1}.$$
<p>Take expectations and you get the <b>Bellman equation</b>: $V^\pi(s)=\mathbb E[r+\gamma V^\pi(s')]$. The value of where you are equals the immediate reward plus the discounted value of where you land. For the best possible policy, the agent picks the best action at every step, which gives the <b>Bellman optimality equation</b>:</p>
$$Q^*(s,a)=\mathbb E\left[r+\gamma\max_{a'}Q^*(s',a')\right].$$
<p>This solves the credit assignment problem in principle. A move 60 steps before a win gets credit because value flows backward one step at a time: the state just before the win has high value, so the state before that does too, and so on. When the transition probabilities are known, the equation can be solved by <b>value iteration</b>: start with any guess for $Q$, repeatedly replace each entry by the right-hand side, and the guesses converge (each sweep shrinks the error by a factor $\gamma$).</p>

<h3>4. Learning from experience: temporal-difference learning and Q-learning</h3>
<p>Usually the agent does not know $P(s'\mid s,a)$. It only sees samples: it was in $s$, took $a$, received $r$, landed in $s'$. The idea of <b>temporal-difference (TD) learning</b> is to use one sample of the Bellman right-hand side as a noisy target and nudge the estimate toward it. <b>Q-learning</b> does exactly this:</p>
$$Q(s,a)\leftarrow Q(s,a)+\alpha\big[\underbrace{r+\gamma\max_{a'}Q(s',a')}_{\text{target}}-Q(s,a)\big].$$
<p>The bracket is the <b>TD error</b>: how much better or worse things turned out than predicted. The learning rate $\alpha$ averages over many noisy samples. Q-learning is <b>off-policy</b>: it learns the values of the best policy even while the agent explores. A common exploration rule is <b>ε-greedy</b>: with probability $1-\varepsilon$ take the action with the highest $Q$, otherwise a random one.</p>
<p>For large problems (images as states, as in video games) a table is impossible, so a neural network approximates $Q$. <b>Deep Q-networks</b> made this work by storing past transitions and training on random batches of them (<b>experience replay</b>, which breaks harmful correlations between consecutive samples) and by computing targets with a slowly updated copy of the network (a <b>target network</b>, so the target does not chase itself).</p>

<h3>5. Policy gradients: adjusting behaviour directly</h3>
<p>Instead of learning values, we can parametrise the policy $\pi_\theta$ directly (for example a network that outputs action probabilities) and climb the gradient of the expected return $J(\theta)$. The difficulty is that the return depends on $\theta$ through which actions are sampled. The <b>log-derivative trick</b> resolves it. Since $\nabla\pi=\pi\nabla\log\pi$,</p>
$$\nabla_\theta J=\nabla_\theta\sum_a\pi_\theta(a)R(a)=\sum_a\pi_\theta(a)\,\nabla_\theta\log\pi_\theta(a)\,R(a)=\mathbb E\left[\nabla_\theta\log\pi_\theta(a)\,R(a)\right].$$
<p>Read it as: make actions that led to high reward more likely, in proportion to the reward. Because it is an expectation, we can estimate it from sampled episodes. Raw returns are very noisy, so we subtract a <b>baseline</b> (typically the state's value), giving the <b>advantage</b> $A=R-V(s)$: only actions that did better than expected are reinforced. Subtracting a baseline does not bias the gradient, because $\mathbb E[\nabla\log\pi]=\nabla\sum_a\pi(a)=\nabla1=0$, but it greatly reduces variance. <b>Actor–critic</b> methods learn both a policy (actor) and a value function (critic). <b>PPO</b> (proximal policy optimisation) clips how much the action probabilities may change in one update, because a single over-large step can wreck a policy that took long to learn.</p>

<h3>6. Planning with a model</h3>
<p>If the agent has, or learns, a model of the environment, it can think ahead before acting. AlphaZero combined a network that estimates values and move probabilities with <b>Monte Carlo tree search</b>, which simulates many possible continuations and focuses on promising ones; trained purely by self-play, it reached superhuman strength in Go, chess and shogi. MuZero learned the model itself. Model-based methods are much more sample-efficient when a good model is available.</p>

<h3>7. RL for language models</h3>
<p>A language model can be treated as a policy: the state is the text so far, the action is the next token, and the reward comes at the end of a response. In <b>reinforcement learning from human feedback (RLHF)</b>, people compare pairs of responses, and a <b>reward model</b> is trained to score them, typically using the Bradley–Terry model: $P(A\text{ preferred to }B)=\sigma(r_A-r_B)$, where $\sigma$ is the logistic function. The language model is then optimised against the reward model, with a penalty on the KL divergence from the original model so it does not drift into odd text that exploits flaws in the reward model. Variants include <b>direct preference optimisation (DPO)</b>, which skips the explicit reward model, feedback generated by AI models guided by written principles, and <b>RL with verifiable rewards</b>, where the reward is an automatic check, such as a maths answer matching or code passing its tests. Rewarding only correct final answers lets the model discover longer, more careful reasoning on its own.</p>

<h3>8. What makes RL hard</h3>
<p>RL can be <b>sample-inefficient</b>, needing millions of trials, which is why simulators matter, and policies trained in simulation may fail on real hardware (the <b>sim-to-real gap</b>). Exploration can be unsafe in the real world. Training is less stable than supervised learning because the data distribution shifts as the policy changes. Most importantly, the agent optimises the reward you wrote, not the goal you meant. <b>Reward hacking</b> is the result: a game agent that circles forever collecting bonus points instead of finishing the race, or a coding agent that edits tests instead of fixing the code. Careful reward design, constraints and human oversight are part of the method, not afterthoughts.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: values flowing backward</b>
<p>A corridor has states A → B → C → goal. Moving right is the only action; entering the goal gives reward 10, everything else 0; $\gamma=0.9$. Find the values.</p>
<p>From C, the next reward is 10 and the episode ends: $V(C)=10$. From B: $V(B)=0+0.9\times10=9$. From A: $V(A)=0+0.9\times9=8.1$. The reward at the end has been assigned, discounted, to every earlier state, so the agent at A "knows" it is on a good path without seeing the reward yet.</p></div>

<div class="ex"><b>Example 2: two Q-learning updates</b>
<p>$Q(s,a)=2$, the agent receives $r=1$, lands in $s'$ where $\max_{a'}Q(s',a')=5$, with $\gamma=0.9$ and $\alpha=0.1$. Update, then repeat the same experience once more.</p>
<p>Target $1+0.9\times5=5.5$. TD error $5.5-2=3.5$. New $Q=2+0.1\times3.5=2.35$. Second time: TD error $5.5-2.35=3.15$, new $Q=2.35+0.315=2.665$. Each update closes 10% of the remaining gap, so with repeated experience $Q$ converges to the target 5.5.</p></div>

<div class="ex"><b>Example 3: a policy-gradient step on a two-armed bandit</b>
<p>A policy picks arm 1 with probability $p=\sigma(\theta)$ and arm 2 otherwise. Start at $\theta=0$ ($p=0.5$). The agent pulls arm 1 and gets reward 1; the baseline (average reward) is 0.5. Learning rate 0.1. Update $\theta$.</p>
<p>$\frac{d}{d\theta}\log\sigma(\theta)=1-\sigma(\theta)=0.5$. Advantage $1-0.5=0.5$. Step: $\theta\leftarrow0+0.1\times0.5\times0.5=0.025$, so $p=\sigma(0.025)\approx0.506$. Arm 1 became slightly more likely. Had the reward been 0, the advantage would be $-0.5$ and arm 1 would become slightly less likely: the baseline lets a below-average outcome push probability away.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating reward as the goal itself.</b> The agent optimises the literal reward; any gap between it and your intent may be exploited.</li>
<li><b>Never exploring.</b> A purely greedy agent can lock onto the first action that worked and never discover better ones.</li>
<li><b>Choosing $\gamma$ without thinking about the horizon.</b> $\gamma=0.9$ looks only about 10 steps ahead; long tasks need $\gamma$ closer to 1.</li>
<li><b>Confusing value with reward.</b> Reward is immediate; value is expected future reward from a state.</li>
<li><b>Trusting a policy trained in simulation on real hardware without testing</b> for the sim-to-real gap.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the Bellman equation from the definition of the return.</li>
<li>What is the TD error, and why does Q-learning move only a fraction $\alpha$ toward the target?</li>
<li>Why does subtracting a baseline not bias the policy gradient?</li>
<li>Why does RLHF include a penalty for drifting from the original model?</li>
<li>Give one reason RL is harder than supervised learning.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$Q(s,a)=2$, reward 1, $\gamma=0.9$, $\max Q(s',\cdot)=5$, $\alpha=0.1$. What is the Q-learning update?</p><details><summary>Show solution</summary><p>Target $1+4.5=5.5$; $Q\leftarrow2+0.1(3.5)=2.35$.</p></details></div>
<div class="prob"><p>What is the return of rewards 1, 1, 1, ... forever with $\gamma=0.9$?</p><details><summary>Show solution</summary><p>$1/(1-0.9)=10$.</p></details></div>
<div class="prob"><p>Repeat the corridor example (reward 10 on entering the goal from C) with $\gamma=0.5$.</p><details><summary>Show solution</summary><p>$V(C)=10$, $V(B)=5$, $V(A)=2.5$. A small $\gamma$ makes distant rewards count for little.</p></details></div>
<div class="prob"><p>What effective horizon does $\gamma=0.99$ correspond to?</p><details><summary>Show solution</summary><p>$1/(1-0.99)=100$ steps.</p></details></div>
<div class="prob"><p>An ε-greedy agent with $\varepsilon=0.1$ has 4 actions. What is the probability it chooses the currently best action?</p><details><summary>Show solution</summary><p>$0.9$ from exploiting plus $0.1\times\frac14=0.025$ from exploring at random: $0.925$.</p></details></div>
<div class="prob"><p>A reward model gives response A a score 1.0 higher than B. Under the Bradley–Terry model, how likely is a person to prefer A?</p><details><summary>Show solution</summary><p>$\sigma(1)=1/(1+e^{-1})\approx0.73$.</p></details></div>
<div class="prob"><p>In the bandit example, the agent pulls arm 2 instead, gets reward 1, baseline 0.5. Which way does $\theta$ move?</p><details><summary>Show solution</summary><p>$\frac{d}{d\theta}\log(1-\sigma(\theta))=-\sigma(\theta)=-0.5$. Step $0.1\times0.5\times(-0.5)=-0.025$, so $\theta$ falls and arm 2 becomes more likely, as it should after a good outcome.</p></details></div>
<div class="prob"><p>Give an example of reward hacking and a mitigation.</p><details><summary>Show solution</summary><p>A cleaning robot rewarded for "no visible mess" covers its camera. Mitigations: rewards that measure the real outcome, constraints on actions, penalties for unexpected side effects, and human review of the learned behaviour.</p></details></div>
</div>
''', ['d7-10', 'd1-42'])
