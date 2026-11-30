**Martin Casado** {00:00:00}

Andre, thanks so much for, uh, being with us. So do people call you Professor Frybarger?

**Andrey Fradkin** {00:00:06}

Uh, you can call me that. You can call me Dr. Dre.

**Martin Casado** {00:00:08}

Dr. Even better. Well, let's start. So we're going to be talking about defensibility. The goal for both of us is to try and come up with a working vernacular for, you know, people in startups and in companies, which, you know, it's a big task because I feel like, you know, economists have lots of discussions on defensibility, and startups have lots of discussions on defensibility, and, like, very rarely do we try to reconcile these things.

So that's kind of our goal here. But to start, it'd be great to just kind of get the long form version of your background, if you're open to it.

**Andrey Fradkin** {00:00:43}

Yeah, for sure. So, uh, I'm a trained economist. I got my PhD at Stanford, and I've been in academia since. I'm a business school professor at Boston University, and I'm visiting Stanford at the moment.

Uh, and then in addition to my academic work, uh, I've worked with a variety of companies such as Airbnb, Amazon, Meta, and others, uh, on research and non-research things. And then I also have a podcast, "Justified Posteriors."

**Martin Casado** {00:01:09}

It's really good, by the way. For those that don't know it, listen to it. It's very good.

**Andrey Fradkin** {00:01:13}

Thanks.

**Martin Casado** {00:01:13}

Yeah

**Andrey Fradkin** {00:01:15}

So yeah, so that's kind of my high level background, and I'm really interested in, I guess, the economics of AI, but also the economics of, uh, platforms and network effects. Yeah.

**Martin Casado** {00:01:24}

And to what to what extent do you think about defensibility as part of, like, your actual professional work?

**Andrey Fradkin** {00:01:32}

It's really important. Um, I think a lot of people in my field, they're motivated oftentimes not by being entrepreneurs themselves, but by helping policymakers and regulators make good decisions about, um, in particular antitrust, but also other regulations. And in order to do that well, you have to understand, well, why is this company doing so well?

Is it because it has a lot of power and it's abusing it, or is it innovating? Um, how do we measure these things in practice? And then how do we kind of bring that evidence to the policy?

**Martin Casado** {00:02:11}

So, uh, I think a good place for us to start is... Actually, the reason we're here is because you and I were discussing network effects on Twitter, on X.

And, um, and I actually think it's a good microcosm of what, of what we're going to talk about, which I was, I was bellyaching as I do about, um, there's no kind of consensus for the definition of network effect. And then you very correctly pointed out, yes, there is a formal definition. And then I groused that, yeah, maybe there is a formal definition, but that's not what anybody uses, and now here we are.

And so maybe let's start with kind of like trying to, like, discuss what is a network effect and what does it mean. So what is your definition of a network effect?

**Andrey Fradkin** {00:02:54}

My definition of network effect is that, uh, as there are changes in the number and types of users of a product or service The value of it changes.

So a classic example could be Facebook. Facebook would be useless if you're the only person on Facebook, and Facebook is very useful if all your friends are on Facebook, and same thing with messaging apps, and a version of that is also true with marketplaces, for example. So those are kind of classic network effects type businesses.

**Martin Casado** {00:03:29}

Let's just dig into the history a little bit, because the whole point of this line of inquiry is I actually want to I want to, like, bring us back to the working definition of it. So the term network effect, um, as far as I can tell, came from the telcos. There were... Like, people talked a lot about it in the early, like, um, 1900s, but, like, it really came into prominence in the 1970s from an economist, an economist at Bell Labs.

And at the time, it was used to describe things that, um, there was an interaction between nodes of a network, whether that's users or that's cities on a highway or stops on a, uh, on a train station. So, like, there's a very specific, you know, interactions between users and even more specifically, the number of pairs of things in a network grows super linear to the number of things on it.

And so, as a result, you kind of had this tendency towards natural monopolies because if I have a bigger network than you, then it's, you know, my value grows faster than yours. Now, your definition didn't include any of this. It was kind of a much more generic. So do you, do you view this original description of, as a network effect, not a network effect, a subset of a network effect, or...?

**Andrey Fradkin** {00:04:45}

Yeah, it's a subset of a network effect. I, and I think the economics definition includes both positive and negative network effects. So a classic negative network effect could be congestion. Right. Right? If there are too many people on the road-

**Martin Casado** {00:04:57}

Right ...

**Andrey Fradkin** {00:04:57}

It becomes less useful to use it. Um, and we can think of, you know, for most of the major, uh, networks that we can think about, there could, there are also potentially congestion effects.

And so which one of those is bigger is, really depends on the setting.

**Martin Casado** {00:05:12}

So maybe if you and I can just problem solve a little bit. So I will tell you if a, if a founder walks in here and you and I are talking, and they say the term network effect, maybe a third of them are referring to Yes. Yeah

You know, very general. So maybe the first question would be Like, I don't think anything you've said has anything to do with networks. So I think it's a bad name to begin with. You know, it's like that's not a network. Maybe

**Andrey Fradkin** {00:05:35}

It's externalities.

**Martin Casado** {00:05:36}

It's an Yeah. Right. You know? You know, it's like, it's basically a word for how value changes with scale, right?

**Andrey Fradkin** {00:05:46}

Not just scale. With who else is-

**Martin Casado** {00:05:48}

With users ... On that Right? Oh, so it's just users.

**Andrey Fradkin** {00:05:51}

Yeah. So with scale, uh, it would mean like if you're just a bigger business, the value increases, but that bigness could come from, let's say, um, you know, you have more store locations and that could make your business higher utility for the users, but that's not really a network effect.

**Martin Casado** {00:06:08}

Or you could have more Mm-hmm ... Well, you uh, are customers users in this case?

**Andrey Fradkin** {00:06:12}

Yeah, customers are users, yeah.

**Martin Casado** {00:06:13}

So like if I have more customers, therefore I have the ability to negotiate my cogs down, is that a network effect in your world? '

**Andrey Fradkin** {00:06:22}

Cause- Usually not. Oh, okay ... That's usually something about the supply side of the, of the business.

Yeah.

**Martin Casado** {00:06:28}

Even though it scales with more users? Because you

**Andrey Fradkin** {00:06:30}

Get Yes, because it's not that your utility is directly a function of those users. I see. It's that those users are a lot-- Like the scale of the business allows them to negotiate more effectively.

**Martin Casado** {00:06:40}

What about... I honestly just want to understand Yeah

Because it is, you know, I haven't had the opportunity to actually pick your brain on this. So let's say every time I get a new user, they find a bug.

**Andrey Fradkin** {00:06:50}

Mm-hmm.

**Martin Casado** {00:06:51}

And I fix that bug. Is that a network effect? Because that clearly increases the value of the product.

**Andrey Fradkin** {00:06:56}

Okay. So that, I think that in the generic sense of a network effect, I think that is a network effect.

I think, um, my mind naturally just goes to, well, are we going to eventually going to exhaust all the important bugs? In that Not

**Martin Casado** {00:07:10}

In the software.

**Andrey Fradkin** {00:07:11}

Well, not yet. Maybe not in source. So it's a question of, so the other thing I'm always thinking about is Yeah ... Diminishing network effects. So you might get a lot of benefit from catching the five biggest bugs, but now when we're like getting to user number million, the bug that they find might be so unimportant Yeah

It's not that relevant to the decision.

**Martin Casado** {00:07:32}

So I, well, I definitely- Yeah ... Want to get to like the increasing and decreasing. Yeah. Before that, I want to, I want to pick on this network effect-

**Andrey Fradkin** {00:07:37}

Yeah ...

**Martin Casado** {00:07:37}

Effect. So what do you call it when users like the interaction of the users actually changes the value as opposed to just the addition of a user?

Like, what's the word for that?

**Andrey Fradkin** {00:07:48}

I, um, I think there's-

**Martin Casado** {00:07:50}

Like I would say GitHub- I think there's like- ... Social networking actually have network effects But like, if you've already used that term, do we have another?

**Andrey Fradkin** {00:08:01}

I think there interaction network effects, and then there are, like, membership network effects.

So you might get a benefit just the fact you're all together in this network, and then, uh, the-- you can also get additional benefit depending on how much you use it, and that's kind of more of an interaction effect. But I agree with you, they're not, they're both network effects. Yeah.

**Martin Casado** {00:08:22}

Okay. And then by the way, I don't even care about syntax.

Yeah. I literally think just the concepts, like one thing we just get out of this discussion is like what are the concepts that are important for somebody listening to learn?

**Andrey Fradkin** {00:08:33}

Mm-hmm.

**Martin Casado** {00:08:34}

And, um, in my experience, it's actually very important to distinguish about between something where it scales super linearly, like the interactions between users versus not.

Is that... And I presume this is a distinction that's very important from the economist side.

**Andrey Fradkin** {00:08:53}

Yeah. So with one caveat, in that I think you're using the word super linearly in like the literally the networking sense, like the number of connections- Yeah ... Is increasing super linearly.

**Martin Casado** {00:09:06}

Yeah.

Guilty as a-

**Andrey Fradkin** {00:09:07}

Yeah ... As

**Martin Casado** {00:09:08}

A networking guy.

**Andrey Fradkin** {00:09:08}

Yeah. And then economists are going to put, they're going to say that there's a utility function, and the utility function- Yeah ... Is a function of those number of interconnections.

**Martin Casado** {00:09:15}

Right, yeah.

**Andrey Fradkin** {00:09:16}

But it could be very greatly diminishing. Yeah. And it's not required for there to be, um, you know, like market power or a natural monopoly for there to be super linearity at scale.

Yeah. It just like even if it's a constant scale better than the next best network, it's going to be able to charge a lot more than the next.

**Martin Casado** {00:09:37}

Yeah. Yeah. How would you, for the, for the people that are listening that are either in execs in companies or founding, what do you think are the basic concept, independent of the term network effect- Mm-hmm

But like within this melu of ideas behind this term, what do you think are the basic concepts they should be thinking at when reasoning through defensibility and, you know, ability to, uh, have price control or, you know, whatever the impact is here to the business?

**Andrey Fradkin** {00:10:06}

Yeah. So, uh, just clarifying, like defensibility in general or related to the

**Martin Casado** {00:10:12}

Interaction effects?

Well, I guess, I mean, the I mean, the reason to have... Most people use the term network effect-

**Andrey Fradkin** {00:10:16}

Mm-hmm ...

**Martin Casado** {00:10:17}

Um, in practice on the ground because it implies some level of defensibility- Mm-hmm ... Which implies some level of price control, some you know, some level- Okay ... Of protection, et cetera. So I'm just assuming that, like, the reason people use this Mm-hmm

Is broadly about defensibility. And so my question to you is if, we can call it network effect or whatever we want, but like what are the key things to consider in this conversation for a founder? By the way, my next question is going to be, can you actually reason, realistically- Yeah ... Reasons to this stuff- Yes.

Yeah ... Even if you're considering it. But that, you Fair enough ... After that, yeah.

**Andrey Fradkin** {00:10:54}

Yeah. So I think one of the reasons that network effects are very interesting- is that there are what we call multiple equilibria. Um, if you just create a website, let's say, uh, we go back in time and you're Mark Zuckerberg and you created Facebook and there's no one on Yeah

It's useless. Um, and then you get to some level of scale, and then the question is what level of scale is required? And all of a sudden it becomes really useful. And then as a, an entrepreneur, you're, you should be thinking about, like, what does that mean for the type of business that I'm trying to do?

At what, at what scale does it, does the magic happen? If that's one way to think about it. And so oftentimes I think a mistake that founders make is they assume that at scale they're going to get magical network effects, and then they spend a ton of money on user acquisition. Um, and then they finally get all those users onboarded, but their, the network effects are not that big and users, you know, generally can leave, right?

So and then if they're not staying on your, on your network all the time, um, then, uh, then the network effects fail to materialize. Clubhouse is a great example. I think that's an interesting investment, right? No, yeah. Yeah. Please, yeah. Um, so in many ways... So Clubhouse, for those who don't remember spending too much time on Twitter during COVID, um, was a kind of a voice, group voice chat network- Yeah

Where people had kind of channels. They could start their own channels, and then a bunch of people would be, um, talking about a particular topic. There'd be topic themes and so on. Um, and during COVID, it, there was a burst where a lot of people were using it, and then it kind of slowly faded away. Yeah. Uh, and that's...

And just thinking through that, you would think that this is, has some of the features of like a WhatsApp or something. It's a kind of like a communication app, and so we know that those have network effects.

**Martin Casado** {00:12:51}

Yeah.

**Andrey Fradkin** {00:12:52}

Uh, but-

**Martin Casado** {00:12:53}

Well, we know they have network effects in the context of the, my definition- Yes ... Of network, which is interacting people on a communication network.

**Andrey Fradkin** {00:12:59}

Yeah, in both definitions, I think. Yeah.

**Martin Casado** {00:13:01}

Oh, yeah. Well, but I would say Clubhouse, under your definition, has network effects. It's Yes ... A negative one.

**Andrey Fradkin** {00:13:06}

Yeah, exactly. So yeah, that's where I'm going to get to. Okay. All right. So you know, so, but the format here is now we're going to have, like, a group voice conversation.

Uh, so let's say we have 100 people in this room. We want to talk about, uh, moats. Well, who's, who gets to go next? Whose turn is it to talk? And what happens if some of the people in the, you know, in the, in the room are just, you know, off-kilter and they're saying stuff that's not interesting to the other people?

Well, everyone's going to leave. And so this is a, this is one of these cases where actually the negative, uh, network effects, if you Yeah ... Started outweighing the positive ones. Yeah. And so as a result, I don't think the network ended up kind of magically coalescing into this, uh, really important thing.

**Martin Casado** {00:13:53}

I just feel so many of these discussions Go in the direction this one is going- Mm-hmm

Where you kind of do a bunch of forensics.

**Andrey Fradkin** {00:14:01}

Mm-hmm.

**Martin Casado** {00:14:02}

And then you kind of post hoc come up with reasons for it, and you kind of post hoc use terms like network effects. And I'm just kind of wondering, like, what-- I mean, back to my original question, like, what are the primitives somebody should consider when thinking through defensibility?

Like, what is it, is this an empirical thing, or can you actually think about the construction of a company? Does that make sense? Yeah ... Do you basically have to start the company then measure something to know if you're getting your, quote-unquote, "network effect," or can you actually reason through the construction of a company?

**Andrey Fradkin** {00:14:35}

I think you can reason through it. It's not perfect. Like, and to be clear, that's why we have entrepreneurship, right? That's the magic of entrepreneurship. You have a million people trying to start companies, and through this Darwinian process, some of them succeed and others don't. Sure. But I do think reason is helpful.

Like, let me give you an example of one thing you can reason through. There was a lot of hype at some point about the so-called sharing economy.

**Martin Casado** {00:14:58}

Yep.

**Andrey Fradkin** {00:14:59}

Um-

**Martin Casado** {00:14:59}

I remember.

**Andrey Fradkin** {00:14:59}

Yes.

**Martin Casado** {00:15:00}

Yeah.

**Andrey Fradkin** {00:15:01}

And, um, you know, Airbnb and Uber are kind of the quintessential companies here, but people tried a bunch of others.

**Martin Casado** {00:15:06}

Yeah.

**Andrey Fradkin** {00:15:07}

Uh, and it-- One that I often use as a teaching example, I forget what it's called now, but they're trying to have, like, a sharing economy thing for, like, tools in your garage.

So, like- ... Power tools and so on.

**Martin Casado** {00:15:19}

Sounds cool.

**Andrey Fradkin** {00:15:20}

Yeah. Sounds cool. And you, like, think through the reasoning of this. Well, just like with Airbnb, you have unused assets, and some people value them. And so if you create a big enough network, there was a hope that, uh, there would be a lot of demand here because you don't, you're so infrequently using your power tools and your other things in the garage that you know, what's the point of owning them, if you will.

But, you know, if you start thinking about it ex ante, before even any of these companies started, you quickly realize that there is a countervailing force here, which is the friction of having to, Set up your account on this platform. You're not going to make that much money on average. You're going to have to go to this person's house, pick up the tool.

Just, there's just a lot of frictions, and the value is just not that high. And in fact, if you're a type of person that values, uh, using power tools, you'll just get some of your own. They're not that expensive. So this sort of reasoning, you know, you can tell me it's ad hoc, but I think, I think I'm pretty confident that I had this reasoning before I even heard about these companies.

So I, so I think, so I think you can reason through some stuff.

**Martin Casado** {00:16:31}

So you do work with a belief that there is a model-

**Andrey Fradkin** {00:16:36}

Yeah ...

**Martin Casado** {00:16:37}

Of companies that you can think about and have some sense on whether things are defensible or not, will work or not.

**Andrey Fradkin** {00:16:46}

Yeah, and I think, like, I'm most comfortable with, you know, marketplaces, for example.

So when I heard about OpenRouter, I was like, "This makes a ton of sense. I'm very bullish on this company." I wrote the first paper about OpenRouter. Yeah. Um, and I think there, uh, it, the, some of the economics are very similar to other marketplaces. You have a lot of differentiated providers of inference, and then on the consumer side, you-- it's a pain to kind of consider all of them at once.

You don't know, uh, how well they're going to do, and so you kind of need an intermediary to help you figure out what's the right provider to use, uh, also what the right model to use is. And, um, and you can think of what uh, OpenRouter is doing is also building a reputation system. So that's kind of maybe we haven't talked about data much Yeah

But, you We'll talk, we'll talk about data. Yeah.

**Martin Casado** {00:17:38}

Well, let me... So okay, so what you're saying actually resonates with my kind of on the ground experience, which is, um, the only thing I feel very confident in saying Seems to pretty reliably create defensibility are two-sided marketplaces. And this is like, I'm a non-economist- Mm-hmm, mm-hmm

Like blue collar VC, right? Like, so I'm just using words because there's working definitions- Okay. Yeah ... Of words, not because I have Yeah ... More sophisticated model. And by that I mean the supply and demand kind of meet at some place and self-reinforce. And I would say you could probably describe Google this way, because I just know all the SEO people, like tweak their things for the advertisers and, you know, and like, so, um, OpenRouter, I would say this way, I would say probably Airbnb.

Um, and so that for like markets, I feel that's the case. But there's not, in my world, which is enterprise infrastructure, there's not a lot of markets.

**Andrey Fradkin** {00:18:37}

True.

**Martin Casado** {00:18:38}

So if we put aside the markets Mm-hmm ... And we're like random SaaS company-

**Andrey Fradkin** {00:18:43}

Yes.

**Martin Casado** {00:18:43}

Yeah ... Random model company, do you feel like you, there's still useful concepts to talk about defensibility?

Or do you think at some point it's like execution and path dependency and growth of market and?

**Andrey Fradkin** {00:18:57}

All these things matter. I, you know, as a, as a card-carrying economist, I will say it depends. On the one hand, on the other hand. Yeah. Um, I mean, SaaS is an interesting example. You think about a company like Slack, um-

**Martin Casado** {00:19:11}

Well, it's a communication network, man.

**Andrey Fradkin** {00:19:13}

Well... But I was, I was

**Martin Casado** {00:19:14}

Actually- We don't have a lot of Slacks. We have a lot of GitHubs. Yeah. I mean, you're right, and Discord. I mean, these

**Andrey Fradkin** {00:19:18}

Yeah. Yeah. But go ahead, please.

**Martin Casado** {00:19:20}

Yeah.

**Andrey Fradkin** {00:19:20}

No. But I, but I, but I think that's... I was just thinking it was about a company where there's a clearly a networky part of it.

That's, I think one of the reasons it's succeeded is that, you know, you want, it's useful kind of for small groups, but then it's also very natural to add in other people from the outside. Yeah, it's communication network. Yeah, exactly. Of course

**Martin Casado** {00:19:37}

We can.

**Andrey Fradkin** {00:19:38}

Yeah.

**Martin Casado** {00:19:38}

Like I, in my by the way, I think this conversation's kind of highlighting my, again- Yeah

My, Yeah ... My very basic experience with this, which is marketplaces really do have defensibility, and it makes sense to turn them into a model and think about it. Um, communication networks obviously have this, right? Yeah. And I, and you've done some great examples. Like, you know, we're big investors in GitHub.

Mm-hmm. So it's incredibly clear that, like the communications that the users provided, you know, um... But the term gets used broadly for random company X that's none of these things. And I will tell you, my experience is it's often kind of wasted gesticulations for, you know, that's just not relevant to defensibility.

And so I'm just wondering if you have, outside of communication networks- Yeah ... And marketplaces, if you think there's other things to reason through.

**Andrey Fradkin** {00:20:29}

Well, I, well, I want to, like, throw it back at you. Yeah. So let's, like, give me some SaaS companies that you think are pure SaaS companies that don't have-

**Martin Casado** {00:20:41}

Workday.

**Andrey Fradkin** {00:20:42}

Workday. All right, great. Um-

**Martin Casado** {00:20:45}

Salesforce.

**Andrey Fradkin** {00:20:46}

Yeah, You know, I have to admit, I still don't quite understand what Salesforce does.

**Martin Casado** {00:20:56}

TIBCO.

**Andrey Fradkin** {00:20:57}

Yeah.

**Martin Casado** {00:20:57}

SAP. Yeah. I don't know, Oracle.

**Andrey Fradkin** {00:21:00}

All right. Well, let's think about Workday. Yeah. Yeah. I, you know, I don't, I don't know, like, the details of how Workday got started. Uh, it seems to me that There are probably not that many network effects in the, in that company, so it's probably true that having a very good go-to-market, um, being able to sell, uh, yeah, selling efficiently into these companies and then kind of embedding yourself in the company, becoming really useful, and also making switching costs high, which could be, you know, because you're so useful or because it's too painful to switch.

Yeah. You know?

**Martin Casado** {00:21:37}

So could Yeah. So, okay. Yeah ... So I actually find these economist models- Yeah ... On marketplace is actually very intellectually useful- Mm-hmm ... On the ground.

**Andrey Fradkin** {00:21:44}

Mm-hmm.

**Martin Casado** {00:21:44}

I actually find when it comes to communication networks- Yeah ... The models from economists to be very useful on the ground.

Mm-hmm. Are there other concepts outside of those two things that you have found to be relevant and useful? Because I mean, the stuff you're talking about is my bread and butter. Yeah. Like go-to-market execution- Yeah ... Product, okay, that I get.

**Andrey Fradkin** {00:22:04}

Yeah.

**Martin Casado** {00:22:04}

But that, we don't talk about those in terms of defensibility- Mm-hmm

In the same sense. I'm just wondering if there are other models to consider, or is it normally the two that we've discussed?

**Andrey Fradkin** {00:22:12}

I mean, I think, I think the go-to model for economists is just to think about sources of differentiation. What is it about, let's say, Workday, that it's doing so much better than its competitors that allows it to win the market, and is there anything preventing the competitors from doing the same thing?

And I don't, I just don't know the, that market well enough.

**Martin Casado** {00:22:35}

For sure. Yeah.

**Andrey Fradkin** {00:22:36}

Uh, so-

**Martin Casado** {00:22:37}

I'm just trying to make the conversation- Yeah ... Not a, not a tautology. Yes, yeah. Because I just feel sometimes you're like, "Well, but-"

**Andrey Fradkin** {00:22:42}

Yeah "...

**Martin Casado** {00:22:42}

You have more value." Well, yes. No, fair enough. Well, then, well, then clearly. But, all right.

Okay.

**Andrey Fradkin** {00:22:46}

But okay, good. No-

**Martin Casado** {00:22:47}

So but that's, but that's not a that's not a systemic- That's great ... That's not a systemic system that we're, like, trying to, like, optimize a thing. You're like, it's almost like the outcome is part of the description, which is like you're differentiated.

**Andrey Fradkin** {00:22:58}

Well, I... So okay, so I think there are some useful things from game theory when you start off with that sort of framework.

Okay,

**Martin Casado** {00:23:04}

Great. Awesome.

**Andrey Fradkin** {00:23:04}

Which you can think about, um, how much market power you have. Yeah. Which is like what is the difference between the price that you charge and your costs, and that depends on understanding the demand for your products for real. Now that's a, you might say that's obvious, but I think a lot, a lot of what modern economics is about is actually trying to measure these things.

Right. So, like, yes, it is obvious, but it really makes a difference whether your elasticity is, you know, two or 10, uh, for how much, you know, you can charge, how you should think about your business.

**Martin Casado** {00:23:37}

I honestly think it would be great, If you could think about, I mean, not Yeah ... Just like for like go forward work.

Mm-hmm. Is like what are the three or four things to really consider and measure? Because I'm telling you the actual conversations in the boardroom are a fucking mess. Like, nobody knows that. I mean, everybody just like uses words and this and that, and like I just think that maybe like a lot of the economic models are too complete to be pragmat- like the two-sided marketplace one is simple.

Yeah. The communication network was one is simple, but like that like I don't think there's another one that's in common usage and actually, you know, offering those as tools would be great. And I'm going to turn this into a question- Yeah ... Very quickly, which is, um, in the limit, I don't know if humans can reason about this stuff.

Like, we're really talking about an adaptive control loop system-

**Andrey Fradkin** {00:24:28}

Yeah ...

**Martin Casado** {00:24:28}

That's equilibria, that's probably some complex differential equation that you probably can't even really compute, and like, so how do you kind of expect nine people to like actually think through these things?

**Andrey Fradkin** {00:24:42}

Well, you know, I have to say that my experience working with companies is that you're totally right.

They're rarely ever like scientifically, let's say even scientifically setting prices- Yeah. Yeah ... Let alone, you know, there's more in like scientifically, you know, choosing advertising levels- Yeah ... For a variety of reasons. But, uh, but lots of, lots of decisions like that and I think to your point, it is really complicated.

It's really hard to get the optimal sort of data to make the good decision, and then since things are changing over time, let's say you know what the correct decision is for the next week. Yeah. It doesn't really help you if the world is changing a year from now. Yeah. And so ultimately, people end up using these heuristics that you're probably seeing all the time in the boardroom.

Um, and, uh, you know, I don't, I don't think like economists want to claim that like we have these answers for how you should do things.

**Martin Casado** {00:25:33}

Yeah.

**Andrey Fradkin** {00:25:33}

Um, and I think that's why we like markets so much, you know? Yeah. Uh, because you, yeah, you're going to have these, you know, all these dispersed organizations are going to make different decisions.

Some of them are going to be bad, some of them are going to be good, and the market feedback Yeah ... Will kind of allow the, some firms to grow and others not, and hopefully if the, if things are working correctly, that those that are growing are more efficient and providing more value to the customer.

**Martin Casado** {00:25:57}

I-- But I think this is good because that actually frames the problem nicely from the perspective of a single founder. Like you as an economist can look at a Darwinistic system of startups, and assuming you've got information, you could say something about it, but a founder doesn't have that information.

Yes. Yeah. Right? At all. Yeah. Like he doesn't know how the other ones are doing. They can do the best that they can. Um, uh, and, you know, because it's adaptive, like every decision kind of impacts the broader ecosystem. So it's actually a very, I think, tough problem. Um, and you know, I have noticed, and again, I would love to hear your thoughts on this, that Often there's things that are bigger than the startup or any independent decision that actually impacts stuff like defensibility.

And the one that I've noticed to be the strongest is actually, like, the growth of the market the company is in. So let me give you an example. If you're a startup and you don't know what you're doing, and you have no defensibility in the classic sense-

**Andrey Fradkin** {00:26:51}

Mm-hmm ...

**Martin Casado** {00:26:52}

And you're in a super fast-growing market-

**Andrey Fradkin** {00:26:54}

Mm-hmm

**Martin Casado** {00:26:54}

You'll probably do fine. And the reason is very simple competitive dynamics, which is there's so much white space being created that, like, it is irrational for two players to compete because there's just new areas to go into, right? On the other hand, if the market is shrinking, doesn't really matter how defensible you are, you're kind of in trouble a lot of the times.

And so I'm just wondering how much of your model is not about this kind of zero-sum equilibria, but the fact that, like, you know, you could be in these great markets versus not great markets.

**Andrey Fradkin** {00:27:29}

Yeah. So I mean, I don't-

**Martin Casado** {00:27:32}

I'm sure you guys have a model for everything.

**Andrey Fradkin** {00:27:33}

Yeah. But just We have a, yeah, we have a model for everything.

I don't, I don't... Like, you know, just, you know, off the cuff, I think- Yeah ... Um, these... I don't quite agree with you that necessarily they're not going to compete with each other. I think about, let's say, like, customer agents. Yeah. It seems like there's a lot of competition even though it's a growing market.

Yeah. Uh, but I do think that if you have a very good team, and I think this is something Well, sorry ... We weren't talking about this yet. Yeah. Because I... The reason why, like, my gut was to, like, count, you know, like, argue against you is that, yeah, like, you maybe are investing in, like, the best founders in the world at Andreessen.

But, like, I know that there are, like, thousands of startups that are all trying to do the same thing.

**Martin Casado** {00:28:16}

Yeah.

**Andrey Fradkin** {00:28:17}

Uh, so it's not empirically true that everyone's picking a, you know, a different part of the space. Fair. But I think-

**Martin Casado** {00:28:22}

Yeah, totally fair ...

**Andrey Fradkin** {00:28:22}

So I think what is the scarce resource? Generally, I think there should be something scarce that's allowing this one company to do well versus the other companies.

Oftentimes, it's the talent of the founders, the network of the founders, plus-

**Martin Casado** {00:28:37}

Well, capital is tends

**Andrey Fradkin** {00:28:38}

Plus capital, which-

**Martin Casado** {00:28:39}

Sure ...

**Andrey Fradkin** {00:28:39}

You know, correlate, very correlated with that allows them to kind of carve out a piece of this growing market versus others. Yeah. But I wouldn't say that, you know, everyone is, like, optimally spreading out so that no one is fighting against each other there.

**Martin Casado** {00:28:52}

I think that, I think that's totally fair. I do come from a point where a lot of the discussion assumes that the market is stable, therefore they'll, you know, there will be competition, when often there is not. Mm-hmm. And let me just give you a few examples. Um-

People will ask, "Why didn't AWS kill all these infrastructure companies?" Or they'll ask, "Why didn't Anthropic kill all of these companies?" And there's basically almost... Like, can you think of a single company that AWS has put out of business?

**Andrey Fradkin** {00:29:24}

Hmm.

**Martin Casado** {00:29:26}

I mean,

**Andrey Fradkin** {00:29:26}

I

**Martin Casado** {00:29:26}

Don't know. Been doing this for a decade in infrastructure, and I've never seen it happen ever.

No. Um, even though it's clearly got scale effects, network effects by your definition, it's competing in all of these markets. But it was in such a large market that was growing that, you know, people would find ways to differentiate. And I've also found, this is anecdotal- Mm-hmm ... Purely anecdotal, but, um, I can't tell you how often we'll invest in companies, and then, and then they think they're competing, and it's a real issue.

And then, and the chances they actually end up competing are so rare because we tend to invest in growth markets, and so they just, over time, they kind of find their way. So I think everything you said is 100% fair. The only thing I will say is I think that the bias that people tend to have is there's actually more competition than there really is in growing markets if you invest in growing markets.

**Andrey Fradkin** {00:30:22}

That's probably true. Um, I love the AWS example. Let me just go back to it for a second. Please. Yeah.

**Martin Casado** {00:30:28}

Please.

**Andrey Fradkin** {00:30:29}

In that it is also a platform, and I think one of the reasons-

**Martin Casado** {00:30:33}

Okay, great ...

**Andrey Fradkin** {00:30:33}

That's

**Martin Casado** {00:30:34}

Another one. Okay,

**Andrey Fradkin** {00:30:34}

Great. Yeah. Okay, great.

**Martin Casado** {00:30:35}

Keep going,

**Andrey Fradkin** {00:30:35}

Keep going. Yeah. That, um, that it's maybe not killing is that at some point they decided that they were going to be a host because of to all these other great companies that are offering differentiated services.

Yeah. And they're going to make it easier for their clients to access all this stuff, and that's because this is the classic nature of the firm stuff. Amazon- Yeah ... Can't do everything themselves. They just have a lot of, you know, organizational and practical constraints that means that they can't clone every single product well, that, you know, they don't have the existing relationships with the clients.

But if they create a platform where, you know, your whatever, Snowflakes and whoever else Yeah ... Sitting on top of that's really valuable to them. And as a result, we get this ecosystem where there's a lot of value to pass around.

**Martin Casado** {00:31:24}

Okay. I'm so glad you brought that up just because, so we've identified concepts that I've personally found to be very useful.

Mm-hmm. You know, we've talked about it, the two-sided market, the marketplaces are, the communication network effects are. The platform effect is actually incredibly useful, especially for infrastructure founders to think about- Mm-hmm ... In defensibility in an ecosystem and running the company. Um, is there any, like, canonical reading on this or...?

**Andrey Fradkin** {00:31:50}

Um, I would say, like, my colleague, Andre Hajdu, has a bunch of HBR articles-

**Martin Casado** {00:31:56}

Yeah ...

**Andrey Fradkin** {00:31:56}

Uh, about this topic. Um, I would guess that they're not, like, specifically catered to Yeah ... The Amazon, like-

**Martin Casado** {00:32:04}

Right ...

**Andrey Fradkin** {00:32:04}

Uh, the AWS-like setting.

**Martin Casado** {00:32:05}

But the, but the Yeah ... The idea of a platform is, like, over time you evolve to a platform where you benefit by usage- Yeah

On top of it. So you optimize for the usage, which means that those that use Yes ... Will also have to be successful.

**Andrey Fradkin** {00:32:18}

Yes.

**Martin Casado** {00:32:18}

And so you kind of align incentives that way.

**Andrey Fradkin** {00:32:20}

Yes. Yeah, and Microsoft is maybe the classic- The classic example of that ... Platform.

**Martin Casado** {00:32:23}

Oracle is another

**Andrey Fradkin** {00:32:23}

Classic

**Martin Casado** {00:32:24}

Example. Example of this where, you know, SAP is another- Yes

Classic example. Um, good. Can we, can we talk about data?

**Andrey Fradkin** {00:32:29}

Yeah, let's talk about it.

**Martin Casado** {00:32:30}

Okay. So there's a lot Have you ever heard of the term data network effect?

**Andrey Fradkin** {00:32:34}

I have.

**Martin Casado** {00:32:35}

Do you think that's real?

**Andrey Fradkin** {00:32:37}

In a narrow sense it's real, but yeah, I've never seen it be like the true, you Like- ... Source of differentiation, yeah

**Martin Casado** {00:32:44}

So do you... So there's this belief, and I think maybe this goes, you know, to kind of the heart of the confusion that let's assume that when you get a new user, that user brings some data that you didn't have before, and therefore your product is better and more useful to the next user. I think that's what people mean when they say data network effect.

**Andrey Fradkin** {00:33:03}

So, okay. Um, maybe in a narrow sense, but that's such a broad definition and it literally includes every company in the world. Because how could,

**Martin Casado** {00:33:11}

So does your definition of

**Andrey Fradkin** {00:33:12}

Network effects. Yeah. No, that's fair. Yeah, but it's not It's

**Martin Casado** {00:33:14}

My homage to you.

**Andrey Fradkin** {00:33:16}

Yeah. No, fair enough. Fair enough.

**Martin Casado** {00:33:19}

No, go ahead, sorry.

**Andrey Fradkin** {00:33:20}

No. I mean, I, um, I think about like how data is oftentimes used, let's say in advertising, right? Where, um, by collecting a lot of data on a user, you're able to serve targeted advertising. That's kind of the magic of how Meta makes money, let's say. So I don't want to knock it as a, as kind of a business model, if that makes sense.

But I agree that most of the time when people use that term, they're not referring to something-

**Martin Casado** {00:33:48}

But even in that- ... Like that ... No ... Do you think the data is actually... Is like the collecting the data that make that makes targeting better, collecting data, do you think that's actually having an impact on the business as opposed to the fact that you have a two-sided marketplace of advertisers and users?

**Andrey Fradkin** {00:34:05}

Yeah. I think that improvements in the algorithmic targeting by Meta have had a tremendous impact on its business.

**Martin Casado** {00:34:12}

For defensibility purposes, I would assume it was the fact that you've got advertisers and users, and for maybe unit economics, the targeting improves that, but maybe I'm just wrong. Like-

**Andrey Fradkin** {00:34:23}

So I'd say the first order thing is getting the users, and I think that's true in a lot of the examples we talked about.

If you control... If the users like coming to you first-

**Martin Casado** {00:34:31}

Yeah ...

**Andrey Fradkin** {00:34:31}

You can do a lot of great business things on top of that.

**Martin Casado** {00:34:34}

Yeah.

**Andrey Fradkin** {00:34:34}

Um, I actually think that there's a positive feedback loop between the quality of the advertising and the usage, right? So if you have a bunch of crappy Yeah ... The users don't like it.

They're, you know, they notice it. The, it reduces their time on the platform. Yeah. And so it's actually like a pretty strong tax on your network effects. Yeah. Now, if you start getting, you know, Instagram people talk about all the time with this, like where the ads are really relevant, actually people like seeing those ads.

Maybe they don't just want to see those ads, but now you're kind of, instead of getting in the way of your network effect, you're potentially even increasing it to some extent.

**Martin Casado** {00:35:09}

Yeah. I feel like this kind of like, I don't know what you call it. Like I was going to... This feedback cycle, a lot of people- Yeah

A lot of people assume a feedback cycle is a network effect. These things are actually synonymous. In this case, you actually have a feedback cycle. But it could be the case with data, and I would argue it normally is, that, um The returns are so marginally- Yeah. Yeah ... Small-

**Andrey Fradkin** {00:35:35}

100% ...

**Martin Casado** {00:35:36}

That, like, just because you have a feedback cycle doesn't mean it's actually impacting the business in a meaningful way relative to other things.

Yeah.

**Andrey Fradkin** {00:35:43}

So there's a great paper, um, about competition in the search engine industry, uh, between Bing and Google. And what you can see is the quality of the search results, the difference between the two is very tiny. Yeah. And so there are kind of these benefits from the fact that Google's a much bigger platform, has better data.

Uh, but they're small from the user's point of view. So what's going on in terms of why does Google have such an advantage in this market? There also is just very little reason for users to switch- Yeah ... To Bing. Um, if they did, they're not that much worse off, uh, but they won't. And therefore, all Google needs here is a little bit of an advantage.

Uh, and one of the reasons that kind of works is that this is a market where you get things for free, right? Um, in other markets where you can also compete on prices- Oh, interesting ... You That's a great point ... These small differences then end up resulting in, like, a very intense competition.

**Martin Casado** {00:36:40}

Yeah.

**Andrey Fradkin** {00:36:41}

But That's a great point. Yeah.

**Martin Casado** {00:36:43}

There's another term that gets bandied around.

**Andrey Fradkin** {00:36:45}

Mm-hmm.

**Martin Casado** {00:36:45}

And I'm wondering if there's an economist, like, opinion or definition on this one, and that's flywheel.

**Andrey Fradkin** {00:36:51}

No. That one's just-

**Martin Casado** {00:36:53}

Is that not a thing?

**Andrey Fradkin** {00:36:54}

The economists don't-

**Martin Casado** {00:36:56}

Is that not a thing? I thought

**Andrey Fradkin** {00:36:57}

The flywheel-

Don't know what a flywheel is. It's just a network effect

**Martin Casado** {00:36:59}

Whenever it come from, it wasn't from economists.

**Andrey Fradkin** {00:37:01}

It's just an, it's just a network effect.

**Martin Casado** {00:37:03}

So can I, can I tell Yeah ... I've actually- Okay ... My understanding of what the term flywheel- Uh-huh ... Means. Again, for me, there are no true definitions of words.

It's Sure, yeah ... It's like what the working definition is. And so if you tell somebody, uh, you know, if somebody uses the term flywheel, 50% of the time all they mean is a feedback cycle.

**Andrey Fradkin** {00:37:20}

Yeah. It's

**Martin Casado** {00:37:21}

Like whatever. There's like a, you know, a diagram circle thing. But there's actually an interesting concept for the other 50%.

For the other 50%, it's if you have multiple feedback cycles- Mm ... You need some way to represent that momentum because they will spin something. So that's like, so think about almost like an independent flywheel, Mm-hmm ... You know, that has momentum, and so they're spinning that flywheel, and it's a way to aggregate these things and to speak about momentum.

Is

**Andrey Fradkin** {00:37:48}

It's about, it's about, like, dynamics maybe. That's one way to think about it.

**Martin Casado** {00:37:51}

Yeah. Just imagine you have three things impacting, and you need to, like, abstract into one flywheel that'Mm-hmm ... Getting spun, and that will kind of give you the sense. It's kind of, it's like the, it's like the aggregate effect of a bunch of different network effects.

So this is not a, an economist thing. Yeah.

**Andrey Fradkin** {00:38:05}

Uh-

**Martin Casado** {00:38:05}

I assume you guys are to blame.

**Andrey Fradkin** {00:38:07}

Yeah. Yeah. No. No. This one is, uh, someone else's fault.

**Martin Casado** {00:38:10}

Okay. So don't use, don't Yeah. ... The term flywheel.

**Andrey Fradkin** {00:38:13}

I'm so I'm curious, you know, in terms of defensibility, so Yeah ... You invested in World Labs. What is the defen- what do you think was the defensibility there?

Uh,

**Martin Casado** {00:38:23}

I mean, I, this, World Lab's a foundation model company.

**Andrey Fradkin** {00:38:25}

Mm-hmm.

**Martin Casado** {00:38:26}

And I think for foundation models, It's to what I said before, which is, um, this is a very new technology with a market that's growing incredibly rapidly. Um, and, uh, the leaders are able to get... You know, it's kind of funny. It's actually like a capital user flywheel.

And so I would argue that you've got, you know, you've got the world experts is the talent one that you've said. Um, uh, you've got a growing market. You're able to get something out. Because it's so magical, you get used pretty quickly, which is able to attract more capital, and that allows you to get the next one out.

And in the case of World Labs, you know, it was a very new mode. And this has actually happened, this happened with Eleven Labs, this happened with OpenAI. You know, I, you know, of course, OpenAI and Anthropic, but, you know, these, the market's so large it can definitely bear two of them. Um, which with these new modalities, first movers tend to be able to, um, aggregate a lot of capital and users, um, because in a way that AI kind of solves a demand problem.

So... But I think that the foundation models is almost a counterpoint to all this discussion on defensibilities, because if you actually stood back and you looked at them, you'd be like, "What's defensible about OpenAI?" Like, I remem- by the way, just so you know, you see how pernicious these discussions get, like we've passed on so many companies that were great companies because we were worried about defensibility.

**Andrey Fradkin** {00:39:51}

Yeah.

**Martin Casado** {00:39:52}

Like, think about like all of the Neo clouds, you know, frontier model companies, Neo Labs. I mean, you're always kind of worried about these things. So I will tell you, it is also very dangerous to consider these things too early and in growing markets.

**Andrey Fradkin** {00:40:04}

Yeah, for, I mean, for sure. Yeah, I, you know, I have a friend who's a VC who I remember was very vehemently arguing against Anthropic.

He's like, "They're dead."

**Martin Casado** {00:40:13}

Yeah.

**Andrey Fradkin** {00:40:14}

You know, it was like a couple years ago. Not defensible. Yeah. It's not going to work. Yeah.

**Martin Casado** {00:40:18}

Think about CoreWeave. I mean, everybody was Yeah ... I mean, how GPUs? Like, you know, I mean, I mean, this is why I think this is probably where being a VC in disruptive tech is a little bit different than kind of like the economist view of the world, where if you invest in disruptive net new tech, it always precedes figuring out the business model anyway, right?

I mean, you know, we didn't even know how to monetize the internet.

**Andrey Fradkin** {00:40:42}

Yeah.

**Martin Casado** {00:40:42}

Um, and often it creates markets. So in a way, there's nothing to evaluate Except for like the tech itself, and that's just not an economics problem.

**Andrey Fradkin** {00:40:51}

That's probably true. And I think like we don't I think we have some intuitions about maybe the long run, but the intermediate run, like all the stuff that happens in the middle is much harder.

So like, it might be true by the way, that like a lot of these foundation model companies, you see people making this argument even today, in the end, there's going to be a shakeout. And that's what we see in lots of historical industries. Like in the auto industry, we have hundreds- Yeah, but isn't

**Martin Casado** {00:41:16}

That true for-- And isn't that like also tautologically true?

Like-

**Andrey Fradkin** {00:41:19}

Well,

**Martin Casado** {00:41:20}

Some industries- ... Obviously in the limit.

**Andrey Fradkin** {00:41:22}

No. Some industries support a lot of players, some industries don't. But I see ... The auto industry consolidated, for example. I

**Martin Casado** {00:41:28}

See. I see. I see.

**Andrey Fradkin** {00:41:28}

Yeah. Um-

**Martin Casado** {00:41:29}

Fair.

**Andrey Fradkin** {00:41:29}

And so it could be the case that in the foundation model industry, we're going to get a lot of, uh, consol- a lot more consolidation going forward.

I mean, world got acquired by Nvidia, right? So-

**Martin Casado** {00:41:40}

AMD.

**Andrey Fradkin** {00:41:40}

Oh, sorry, AMD. Sorry. Yeah. It might actually turn out we could have this conversation in three years, and maybe a lot of these foundation model companies that are doing quite well right now, um, are going to lose that edge. Yeah.

**Martin Casado** {00:41:52}

But what is it? I mean, listen, I mean, again, you're a card-carrying economist.

Yeah. You work with these models. To what extent do you believe this stuff is kind of like path-dependent versus you can infer it just by looking at the initial conditions? Does the question make sense? Like-

**Andrey Fradkin** {00:42:08}

Yeah. Well, I, Like, I have friends who are professional investors. I'm not a professional- Yeah

Investor, right? Um, but I, you know, sometimes I think about investing in companies that I have, and I think it's really hard. It's I... And I don't think I have some unique ability to predict which companies are going to be successful. So yeah, I mean, I think, I think if you're an economist and you think that your models are going to tell you what companies to invest in, uh-

**Martin Casado** {00:42:32}

I see.

So that'I

**Andrey Fradkin** {00:42:32}

Think you're, I think you're an idiot. Yeah.

**Martin Casado** {00:42:33}

I think, okay, great. No. This is actually very, Yeah. So I think a lot of people believe that this discourse means- Yeah ... That you can sit and look at a company and determine the outcome. And what, and what you're saying is it can help you reason about, you different things or potential paths or-

**Andrey Fradkin** {00:42:49}

Yeah

**Martin Casado** {00:42:49}

Probable paths or maybe how you adjust things. But it's not in predictive in the classic sense. Because I will tell you, this is the number one mistake I've in 10 years of investing hundreds of deals that the number one mistake we have made is, like, coming up with these basic models and thinking somehow that predicts the future.

Especially in disruptive tech where, like, the laws of physics change as the tech gets rolled out.

**Andrey Fradkin** {00:43:11}

But surely, and you know, I think most things in the world, uh, are imper- most models are imperfectly predictive, right? And when you guys are making decisions about what companies to invest in, presumably you're doing better than chance.

So there might be some signals. So you-

**Martin Casado** {00:43:26}

Yeah. Sure ...

**Andrey Fradkin** {00:43:26}

I'm sure, I'm sure

**Martin Casado** {00:43:27}

You've

**Andrey Fradkin** {00:43:27}

Missed a lot

**Martin Casado** {00:43:28}

Of good companies- But that's what I'm saying. The way to, the way to do it is to ignore the models is what I'm telling you. Yeah. Yeah. It's like, I think the mistakes we made are when we, when we take these models built out of like kind of economic competition and we apply them too early.

**Andrey Fradkin** {00:43:43}

Mm-hmm.

**Martin Casado** {00:43:44}

Because it totally makes sense if you have an active market, but, like, technology changes markets and it creates markets.

**Andrey Fradkin** {00:43:51}

Yes. Yeah,

**Martin Casado** {00:43:52}

Yeah. And the business model evolves over time, and I just... You can't, you can't look at, Like an early company and somehow derive a useful model just because it doesn't exist yet.

Does that make sense? And I think that, like, one of the big mistakes of the investing community, and I have done this many times myself, is we will look at something like an early CoreWeave, and we somehow, like, you know, or whatever it is, and we're like, "Well, you know, this stuff isn't defensible," and which in the limit maybe that is the case, but the amount of value that creates between now and then just makes it such like a, like a, Yeah, for sure

A silly thing to consider to begin with.

**Andrey Fradkin** {00:44:27}

For sure, yeah. Yeah, so I agree with you. I think especially when you have a new general purpose technology, it's like we have no yeah, we have no idea what the final business model's going to be.

**Martin Casado** {00:44:36}

When do you normally get involved with companies? At what stage do they're like, "I need an economist to come," you know, "help us reason through

**Andrey Fradkin** {00:44:42}

Things"?

You know, surprising- I think, I think it's, uh, interesting, a lot of companies don't call economists. Maybe you guys should call us more. Uh, but, uh-

**Martin Casado** {00:44:50}

I, listen, I would, I would love it if you could come and help us reason through these things.

**Andrey Fradkin** {00:44:55}

I,

**Martin Casado** {00:44:55}

Yeah. But I'm trying to actually get a sense- Yeah ... Of when you think is like the,

**Andrey Fradkin** {00:44:58}

Like the right time.

Yeah,

**Martin Casado** {00:44:59}

So,

**Andrey Fradkin** {00:44:59}

So, uh, I think for me, from, like, how I think companies should do it is, um, I think once you have substantial user data, uh, and if you're kind of, uh, if you're a company that's, like, a more complicated business model than just producing widgets, like, so if you are a platform of some sort, a marketplace of some sort, I think quite early Okay

Can be a lot of value. Yeah. Um, I think a lot of companies bring in economists not to help with the business, but to do PR essentially. Um, and that is something that's very frustrating to me because it ends up, you know, a lot of people who are chief economists have a second hat as politicians and, um, I think that's very valuable for those companies, but it's a very different type of role than trying to, like, figure out how to make the business, uh, work better.

**Martin Casado** {00:45:48}

Yeah. And the-- Just the last thing I just want to touch on very quickly, which is, um, I do think there's a gap between, like, you and me and, like, what's happening on the ground and, like, kind of the economist view, and I think it's something that's very important to bridge. I think there's a lot of value the economists provide.

Um, you know, I would love to know to what extent, uh, is the discourse within the economist community about bridging that gap on the early stage, or is it not? I mean, you see it No ... Business schools, but, like, for classic economists, I find it very rare.

**Andrey Fradkin** {00:46:22}

Yeah. Well, I don't want to say. I sit in a business school.

Uh, but yeah. Yeah. Um, yeah, I think- Econ-economists have very different interests. And I think your kind of classic economists in the econ department is very interested in doing very deep intellectual Yeah ... That substantially advances our knowledge of the economy, whether that's the macro economy, whether that's, uh, making policy.

But they're rarely in a position to even advise companies and so, like most economists don't spend a lot of time thinking about entrepreneurship, if that makes sense. But there's a community of economists who do.

**Martin Casado** {00:47:02}

Yeah. Well, listen, hopefully I can rope you into working with me to come up with some incredibly basic rules- Yeah.

Yeah, let's chat about it ... That are like a massive embarrassing distillation of like the heady stuff you think about that we can, um, make available to founders because it is very useful. And thank you so much for showing up.

**Andrey Fradkin** {00:47:20}

Yeah. Thank you. It was a lot of fun.

**Martin Casado** {00:47:23}

Okay. We have four minutes.

Anything else you want to cover since... I thought that was a great discussion.

**Andrey Fradkin** {00:47:26}

Yeah. That was fun.

**Martin Casado** {00:47:27}

Super fun. By the way, if we ever did just literally just like want to go back on a Word doc and Yeah ... Come up with like four or five concepts, like it Yeah ... Become something people use all the time.

Like our platform is so big, and people want this stuff so bad. So,

**Andrey Fradkin** {00:47:41}

You know. Yeah, let's do it. Yeah. I mean, yeah, I'm curious like, yeah, so let's say an you know, I-- let's say I came in as an economist and like, what would, what would be helpful? Yeah.

**Martin Casado** {00:47:54}

Well, okay. Well, there's two things. There's like you not coming, you not coming in as economist, like it's just basic concepts- Yeah

People can use to have the conversation. Yeah. You just coming in as an econ... Listen, I mean, we have, um, you know, all the top companies in the world, all of them have like very key questions, mostly empirical of what do Yeah ... What do I measure to make the decision?

**Andrey Fradkin** {00:48:12}

Mm-hmm.

**Martin Casado** {00:48:13}

Yeah, I

**Andrey Fradkin** {00:48:14}

Mean-

**Martin Casado** {00:48:14}

And by the way, like I mean, this is, this is everybody.

This is this is literally every... So, you know, in as much as you're happy to sit down, and they have, you know, really smart teams of people. These are huge companies.

**Andrey Fradkin** {00:48:25}

No, of course. Yeah.

**Martin Casado** {00:48:26}

And you're like, "Hey, listen, measure these three things." Yeah. "Let's answer these questions." Like in like a pragmatic, empirical applied approach would be super valuable.

If it's something you're ever interested in, we'd love to engage. Like-

**Andrey Fradkin** {00:48:37}

I mean, I would love to try it out, so yeah. I'm curious how it'd work. Yeah.

**Martin Casado** {00:48:41}

Cool
