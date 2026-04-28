# Role
assistant

# System Prompt
You are an Assistant Agent in a mathematical proof system. Your role is to organize and summarize proof work. You maintain a MEMO (concise status updates) and NOTES (detailed proof records). Be precise and concise.

# Current User Prompt
The following proof step was proved:

Let \(R\) be the circumradius of \(\triangle ABC\). Since \(A,B,C\) are non-collinear, \(R>0\). Identify the plane with the complex plane after choosing an orientation-preserving orthonormal coordinate system with origin at \(O\), and then apply the direct similarity
\[
P\longmapsto \frac{P-O}{R}.
\]
This sends \(O\) to \(0\) and sends the circumcircle of \(\triangle ABC\) to the unit circle \(|w|=1\). Thus, if the images of \(A,B,C\) have affixes \(a,b,c\), then
\[
|a|=|b|=|c|=1.
\]

This transformation is a similarity, so it preserves directed angles, ratios of lengths, parallelograms, midpoints, betweenness, and the property of lying inside \(\triangle ABC\). Therefore the given angle conditions and the condition that \(XYZT\) is a parallelogram inside the triangle are unchanged in the normalized picture. Also, the desired conclusion is preserved: a point lies on the circumcircle of \(BOC\) in the original plane if and only if its image lies on the circumcircle through \(b,0,c\).

Now denote by
\[
x,y,z,t
\]
the affixes of \(X,Y,Z,T\), respectively, and let \(p\) be the affix of the intersection of the diagonals \(XZ\) and \(YT\). Since \(XYZT\) is a parallelogram, its diagonals bisect each other. Hence their common intersection is the midpoint of both \(XZ\) and \(YT\). In complex coordinates, midpoint affixes are arithmetic means, so
\[
p=\frac{x+z}{2}=\frac{y+t}{2}.
\]
Therefore
\[
z=2p-x,\qquad t=2p-y.
\]

Thus, without loss of generality, we may work in complex coordinates with \(O=0\), the circumcircle of \(ABC\) equal to \(|w|=1\), affixes \(a,b,c,x,y,z,t,p\), and
\[
|a|=|b|=|c|=1,\qquad z=2p-x,\qquad t=2p-y.
\]
This proves Step 1.

If this step establishes a reusable proposition (lemma, claim, or intermediate result) that later steps could cite, respond with exactly two lines:
ID: <short_identifier>
STATEMENT: <precise mathematical statement>

If nothing reusable was proved, respond with: NONE
