## Timestamps

00:00:00 – Founders vs. economists
00:02:11 – Defining network effects
00:04:45 – Negative network effects
00:10:54 – The user acquisition mistake
00:12:09 – Why Clubhouse faded
00:13:53 – Moats before launch
00:16:46 – The case for OpenRouter
00:18:57 – SaaS moats
00:25:57 – Growing markets
00:28:52 – AWS and platforms
00:32:30 – Data network effects
00:35:43 – Google's tiny edge
00:36:43 – Flywheels
00:38:13 – Foundation models
00:41:52 – Ignoring the models
00:44:36 – When to call an economist

## Transcript

### 00:00:00 – Founders vs. economists

**Martin Casado**

Andrey, thanks so much for being with us. Do people call you [Professor Fradkin](https://www.bu.edu/questrom/profiles/andrey-fradkin)?

**Andrey Fradkin**

You can call me that. You can call me Dr. Dre.

**Martin Casado**

Dr. Even better. Well, let's start. So we're going to be talking about defensibility. The goal for both of us is to try and come up with a working vernacular for people in startups and in companies. It's a big task, because I feel like economists have lots of discussions on defensibility, and startups have lots of discussions on defensibility, and very rarely do we try to reconcile these things.

That's our goal here. To start, it'd be great to just get the long-form version of your background, if you're open to it.

**Andrey Fradkin**

Yeah, for sure. I'm a trained economist. I got my PhD at Stanford, and I've been in academia since. I'm a business school professor at Boston University, and I'm visiting Stanford at the moment. In addition to my academic work, I've worked with a variety of companies, such as Airbnb, Amazon, Meta and others, on research and non-research things. I also have a podcast, [*Justified Posteriors*](https://empiricrafting.substack.com/podcast).

**Martin Casado**

It's really good, by the way. For those that don't know it, listen to it. It's very good.

**Andrey Fradkin**

Thanks. That's my high-level background. I'm really interested in, I guess, the economics of AI, but also the economics of platforms and network effects.

**Martin Casado**

To what extent do you think about defensibility as part of your actual professional work?

**Andrey Fradkin**

It's really important. A lot of people in my field are motivated oftentimes not by being entrepreneurs themselves, but by helping policymakers and regulators make good decisions about, in particular, antitrust, but also other regulations. In order to do that well, you have to understand, "Well, why is this company doing so well? Is it because it has a lot of power and it's abusing it, or is it innovating?" How do we measure these things in practice? Then how do we bring that evidence to the policy?

### 00:02:11 – Defining network effects

**Martin Casado**

Actually, the reason we're here is because you and I were discussing network effects on Twitter, on X. I actually think it's a good microcosm of what we're going to talk about. I was bellyaching, as I do, that there's no consensus for the definition of network effect. Then you very correctly pointed out, "Yes, there is a formal definition." Then I groused, "Yeah, maybe there is a formal definition, but that's not what anybody uses." Now here we are.

So maybe let's start with trying to discuss what is a network effect and what does it mean. What is your definition of a network effect?

**Andrey Fradkin**

My definition of network effect is that as there are changes in the number and types of users of a product or service, the value of it changes.

A classic example could be Facebook. Facebook would be useless if you're the only person on Facebook, and Facebook is very useful if all your friends are on Facebook. Same thing with messaging apps, and a version of that is also true with marketplaces, for example. So those are classic network-effects-type businesses.

**Martin Casado**

Let's just dig into the history a little bit, because the whole point of this line of inquiry is I actually want to bring us back to the working definition of it. The term "network effect," as far as I can tell, came from the telcos. People talked a lot about it in the early 1900s, but it really came into prominence in the 1970s from [an economist at Bell Labs](https://ideas.repec.org/a/rje/bellje/v5y1974ispringp16-37.html).

At the time, it was used to describe things where there was an interaction between nodes of a network, whether that's users or cities on a highway or stops on a train station. There are very specific interactions between users. Even more specifically, the number of pairs of things in a network grows superlinearly to the number of things on it.

As a result, you had this tendency towards natural monopolies, because if I have a bigger network than you, my value grows faster than yours. Now, your definition didn't include any of this. It was much more generic. Do you view this original description as a network effect, not a network effect, a subset of a network effect, or…?

### 00:04:45 – Negative network effects

**Andrey Fradkin**

Yeah, it's a subset of a network effect. I think the economics definition includes both positive and negative network effects. A classic negative network effect could be congestion. If there are too many people on the road, it becomes less useful to use it. For most of the major networks that we can think about, there are also potentially congestion effects. Which one of those is bigger really depends on the setting.

**Martin Casado**

Maybe you and I can just problem-solve a little bit. I will tell you, if a founder walks in here and you and I are talking, and they say the term "network effect," maybe a third of them are referring to… very general.

Maybe the first question would be, I don't think anything you've said has anything to do with networks. So I think it's a bad name to begin with. That's not a network. Maybe —

**Andrey Fradkin**

[It's externalities.](https://ideas.repec.org/a/aea/aecrev/v75y1985i3p424-40.html)

**Martin Casado**

Yeah. Right. It's basically a word for how value changes with scale, right?

**Andrey Fradkin**

Not just scale. With who else is on that.

**Martin Casado**

With users, right? Oh, so it's just users.

**Andrey Fradkin**

Yeah. With scale, it would mean that if you're just a bigger business, the value increases. But that bigness could come from, let's say, you have more store locations, and that could make your business higher utility for the users, but that's not really a network effect.

**Martin Casado**

Or you could have more customers. Well, are customers users in this case?

**Andrey Fradkin**

Yeah, customers are users.

**Martin Casado**

If I have more customers, and therefore I have the ability to negotiate my COGS down, is that a network effect in your world?

**Andrey Fradkin**

Usually not. That's usually something about the supply side of the business.

**Martin Casado**

Even though it scales with more users? Because you get —

**Andrey Fradkin**

Yes, because it's not that your utility is directly a function of those users. It's that the scale of the business allows them to negotiate more effectively.

**Martin Casado**

I honestly just want to understand, because I haven't had the opportunity to actually pick your brain on this. Let's say every time I get a new user, they find a bug, and I fix that bug. Is that a network effect? Because that clearly increases the value of the product.

**Andrey Fradkin**

In the generic sense of a network effect, I think that is a network effect. My mind naturally just goes to, "Well, are we going to eventually exhaust all the important bugs?"

**Martin Casado**

Not in the software.

**Andrey Fradkin**

Well, not yet. Maybe not in source. The other thing I'm always thinking about is diminishing network effects. You might get a lot of benefit from catching the five biggest bugs, but now when we're getting to user number million, the bug that they find might be so unimportant that it's not that relevant to the decision.

**Martin Casado**

I definitely want to get to the increasing and decreasing. Before that, I want to pick on this network effect. What do you call it when the interaction of the users actually changes the value, as opposed to just the addition of a user? What's the word for that?

**Andrey Fradkin**

I think there's —

**Martin Casado**

I would say GitHub, social networking, actually have network effects. But if you've already used that term, do we have another?

**Andrey Fradkin**

I think there are [interaction network effects, and then there are membership network effects](https://econpapers.repec.org/RePEc:bla:randje:v:37:y:2006:i:3:p:645-667). You might get a benefit just from the fact you're all together in this network. You can also get additional benefit depending on how much you use it, and that's more of an interaction effect. But I agree with you, they're both network effects.

**Martin Casado**

By the way, I don't even care about syntax. I literally think just the concepts. One thing we just get out of this discussion is, what are the concepts that are important for somebody listening to learn?

In my experience, it's actually very important to distinguish between something where it scales superlinearly, like the interactions between users, versus not. I presume this is a distinction that's very important from the economist side.

**Andrey Fradkin**

Yeah, with one caveat, in that you're using the word "superlinearly" in literally the networking sense, like the number of connections is increasing superlinearly.

**Martin Casado**

Yeah. Guilty, as a networking guy.

**Andrey Fradkin**

Yeah. Economists are going to say that there's a utility function, and the utility function is a function of the number of interconnections. But it could be very greatly diminishing. It's not required for there to be market power or a natural monopoly for there to be superlinearity at scale. Even if it's a constant scale better than the next-best network, it's going to be able to charge a lot more than the next.

**Martin Casado**

For the people that are listening that are either execs in companies or founding, what do you think are the basic concepts? Independent of the term "network effect," but within this milieu of ideas behind this term, what do you think are the basic concepts they should be thinking at when reasoning through defensibility and ability to have price control, or whatever the impact is here to the business?

**Andrey Fradkin**

Just clarifying, defensibility in general or related to the interaction effects?

**Martin Casado**

Well, most people use the term "network effect" in practice, on the ground, because it implies some level of defensibility, which implies some level of price control, some level of protection, et cetera. So I'm just assuming that the reason people use this is broadly about defensibility. My question to you is, we can call it network effect or whatever we want, but what are the key things to consider in this conversation for a founder?

By the way, my next question is going to be, can you actually, realistically reason to this stuff, even if you're considering it? But that's after that.

### 00:10:54 – The user acquisition mistake

**Andrey Fradkin**

One of the reasons that network effects are very interesting is that there are what we call multiple equilibria. If you just create a website, let's say we go back in time and you're Mark Zuckerberg and you created Facebook and there's no one on it, it's useless. Then you get to some level of scale, and the question is, what level of scale is required? All of a sudden it becomes really useful. As an entrepreneur, you should be thinking about, "What does that mean for the type of business that I'm trying to do? At what scale does the magic happen?" That's one way to think about it.

Oftentimes, I think a mistake that founders make is they assume that at scale they're going to get magical network effects, and then they spend a ton of money on user acquisition. They finally get all those users onboarded, but the network effects are not that big, and users generally can leave. If they're not staying on your network all the time, then the network effects fail to materialize. [Clubhouse is a great example](https://www.cnbc.com/2023/04/27/clubhouse-layoffs-app-reached-4-billion-valuation-during-pandemic.html). [I think that's an interesting investment](https://fortune.com/2021/04/19/andreessen-horowitz-leads-yet-another-round-in-clubhouse/), right?

**Martin Casado**

No, yeah. Please.

### 00:12:09 – Why Clubhouse faded

**Andrey Fradkin**

Clubhouse, for those who don't remember spending too much time on Twitter during COVID, was a group voice chat network where people had channels. They could start their own channels, and then a bunch of people would be talking about a particular topic. There'd be topic themes and so on. During COVID, there was a burst where a lot of people were using it, and then it slowly faded away.

Just thinking through that, you would think that this has some of the features of a WhatsApp or something. It's a kind of communication app, and we know that those have network effects.

**Martin Casado**

Well, we know they have network effects in the context of my definition of network, which is interacting people on a communication network.

**Andrey Fradkin**

Yeah, in both definitions, I think.

**Martin Casado**

But I would say Clubhouse, under your definition, has network effects. It's just a negative one.

**Andrey Fradkin**

Exactly. That's where I'm going to get to. The format here is now we're going to have a group voice conversation.

Let's say we have 100 people in this room. We want to talk about moats. Well, who gets to go next? Whose turn is it to talk? What happens if some of the people in the room are just off-kilter and they're saying stuff that's not interesting to the other people?

Well, everyone's going to leave. This is one of these cases where actually the negative network effects, if you will, started outweighing the positive ones. As a result, I don't think the network ended up magically coalescing into this really important thing.

### 00:13:53 – Moats before launch

**Martin Casado**

I just feel so many of these discussions go in the direction this one is going, where you do a bunch of forensics. Then you post hoc come up with reasons for it, and you post hoc use terms like network effects. I'm just wondering, back to my original question, what are the primitives somebody should consider when thinking through defensibility?

Is this an empirical thing, or can you actually think about the construction of a company? Does that make sense? Do you basically have to start the company, then measure something to know if you're getting your "network effect," or can you actually reason through the construction of a company?

**Andrey Fradkin**

I think you can reason through it. It's not perfect. To be clear, that's why we have entrepreneurship, right? That's the magic of entrepreneurship. You have a million people trying to start companies, and through this Darwinian process, some of them succeed and others don't. But I do think reason is helpful.

Let me give you an example of one thing you can reason through. There was a lot of hype at some point about the so-called sharing economy.

**Martin Casado**

I remember.

**Andrey Fradkin**

Airbnb and Uber are the quintessential companies here, but people tried a bunch of others. One that I often use as a teaching example, I forget what it's called now, but they were trying to have a sharing economy thing for tools in your garage. Power tools and so on.

**Martin Casado**

Sounds cool.

**Andrey Fradkin**

Sounds cool. You think through the reasoning of this. Well, just like with Airbnb, you have unused assets, and some people value them. If you create a big enough network, there was a hope that there would be a lot of demand here, because you're so infrequently using your power tools and your other things in the garage. What's the point of owning them, if you will?

But if you start thinking about it ex ante, before even any of these companies started, you quickly realize that there is a countervailing force here, which is the friction of having to set up your account on this platform. You're not going to make that much money on average. You're going to have to go to this person's house, pick up the tool.

There are just a lot of frictions, and the value is just not that high. In fact, if you're a type of person that values using power tools, you'll just get some of your own. They're not that expensive. This sort of reasoning, you can tell me it's ad hoc, but I'm pretty confident that I had this reasoning before I even heard about these companies.

So I think you can reason through some stuff.

**Martin Casado**

So you do work with a belief that there is a model of companies that you can think about and have some sense on whether things are defensible or not, will work or not.

### 00:16:46 – The case for OpenRouter

**Andrey Fradkin**

Yeah, I'm most comfortable with marketplaces, for example.

When I heard about [OpenRouter](https://openrouter.ai/), I was like, "This makes a ton of sense. I'm very bullish on this company." [I wrote the first paper about OpenRouter](https://arxiv.org/pdf/2504.15440). There, some of the economics are very similar to other marketplaces. You have a lot of differentiated providers of inference, and then on the consumer side, it's a pain to consider all of them at once.

You don't know how well they're going to do, so you need an intermediary to help you figure out what's the right provider to use, and also what the right model to use is. You can think of what OpenRouter is doing as also building a reputation system. Maybe we haven't talked about data much, but we'll talk about data.

**Martin Casado**

What you're saying actually resonates with my on-the-ground experience, which is that the only thing I feel very confident in saying seems to pretty reliably create defensibility is [two-sided marketplaces](https://academic.oup.com/jeea/article-abstract/1/4/990/2280902). I'm a non-economist, like a blue-collar VC, right? I'm just using words because there are working definitions of words, not because I have some more sophisticated model.

By that I mean the supply and demand meet at some place and self-reinforce. I would say you could probably describe Google this way, because I just know all the SEO people tweak their things for the advertisers. OpenRouter, I would say this way. I would say probably Airbnb.

For markets, I feel that's the case. But in my world, which is enterprise infrastructure, there aren't a lot of markets.

So if we put aside the markets part and we're a random SaaS company, a random model company, do you feel like there are still useful concepts to talk about defensibility? Or do you think at some point it's execution and path dependency and growth of market?

### 00:18:57 – SaaS moats

**Andrey Fradkin**

All these things matter. As a card-carrying economist, I will say it depends. On the one hand, on the other hand. SaaS is an interesting example. You think about a company like Slack.

**Martin Casado**

Well, it's a communication network, man.

**Andrey Fradkin**

Well, but I was —

**Martin Casado**

Actually, we don't have a lot of Slacks. We have a lot of GitHubs. You're right, and Discord.

**Andrey Fradkin**

Go ahead, please.

I was just thinking it was about a company where there's clearly a networky part of it. One of the reasons it's succeeded is that it's useful for small groups, but then it's also very natural to add in other people from the outside. Yeah, it's a communication network. Yeah, exactly. Of course.

**Martin Casado**

We can.

By the way, this conversation's highlighting, again, my very basic experience with this, which is that marketplaces really do have defensibility, and it makes sense to turn them into a model and think about it. Communication networks obviously have this, right? You've done some great examples. [We're big investors in GitHub](https://a16z.com/2012/07/09/software-eats-software-development-2/).

So it's incredibly clear, the communications that the users provided… But the term gets used broadly for random company X that's none of these things. I will tell you, my experience is it's often wasted gesticulations. That's just not relevant to defensibility.

I'm just wondering, outside of communication networks and marketplaces, if you think there are other things to reason through.

**Andrey Fradkin**

Well, I want to throw it back at you. Give me some SaaS companies that you think are pure SaaS companies that don't have —

**Martin Casado**

Workday.

**Andrey Fradkin**

Workday. All right, great.

**Martin Casado**

Salesforce.

**Andrey Fradkin**

I have to admit, I still don't quite understand what Salesforce does.

**Martin Casado**

TIBCO.

SAP. I don't know, Oracle.

**Andrey Fradkin**

All right. Well, let's think about Workday. I don't know the details of how Workday got started. It seems to me that there are probably not that many network effects in that company. So it's probably true that having a very good go-to-market, selling efficiently into these companies and then embedding yourself in the company, becoming really useful, and also making switching costs high, which could be because you're so useful or because it's too painful to switch.

**Martin Casado**

Okay. I find these economist models on marketplaces actually very intellectually useful on the ground. I actually find, when it comes to communication networks, the models from economists to be very useful on the ground.

Are there other concepts outside of those two things that you have found to be relevant and useful? Because the stuff you're talking about is my bread and butter. Go-to-market, execution, product, okay, that I get. But we don't talk about those in terms of defensibility in the same sense. I'm just wondering if there are other models to consider, or is it normally the two that we've discussed?

**Andrey Fradkin**

The go-to model for economists is just to think about sources of differentiation. What is it about, let's say, Workday, that it's doing so much better than its competitors that allows it to win the market, and is there anything preventing the competitors from doing the same thing? I just don't know that market well enough.

**Martin Casado**

I'm just trying to make the conversation not a tautology. Because I just feel sometimes you're like, "Well, but you have more value." Well, yes. Well, then, clearly. But all right.

**Andrey Fradkin**

Okay, good.

**Martin Casado**

But that's not a systemic system where we're trying to optimize a thing. It's almost like the outcome is part of the description, which is, "You're differentiated."

**Andrey Fradkin**

Well, I think there are some useful things from game theory when you start off with that sort of framework.

**Martin Casado**

Okay, great. Awesome.

**Andrey Fradkin**

You can think about how much market power you have, which is [the difference between the price that you charge and your costs](https://dx.doi.org/10.2307/2967480). That depends on understanding the demand for your products, for real. Now, you might say that's obvious, but I think a lot of what modern economics is about is actually trying to measure these things.

So yes, it is obvious, but it really makes a difference whether your elasticity is two or 10, for how much you can charge and how you should think about your business.

**Martin Casado**

I honestly think it would be great if you could think about, not now, just for go-forward work, what are the 3-4 things to really consider and measure? Because I'm telling you, the actual conversations in the boardroom are a fucking mess. Nobody knows that. Everybody just uses words and this and that, and I just think that maybe a lot of the economic models are too complete to be pragmatic.

The two-sided marketplace one is simple. The communication network one is simple, but I don't think there's another one that's in common usage, and actually, offering those as tools would be great. I'm going to turn this into a question very quickly, which is, in the limit, I don't know if humans can reason about this stuff.

We're really talking about an adaptive control loop system that's equilibria, that's probably some complex differential equation that you probably can't even really compute. So how do you expect nine people to actually think through these things?

**Andrey Fradkin**

Well, I have to say that my experience working with companies is that you're totally right. They're rarely ever, let's say, even scientifically setting prices, let alone scientifically choosing advertising levels, for a variety of reasons. There are lots of decisions like that, and to your point, it is really complicated.

It's really hard to get the optimal sort of data to make the good decision. Then, since things are changing over time, let's say you know what the correct decision is for the next week. It doesn't really help you if the world is changing a year from now. So ultimately, people end up using these heuristics that you're probably seeing all the time in the boardroom.

I don't think economists want to claim that we have these answers for how you should do things. I think that's why we like markets so much. All these dispersed organizations are going to make different decisions. Some of them are going to be bad, some of them are going to be good, and the market feedback loop will allow some firms to grow and others not. Hopefully, if things are working correctly, those that are growing are more efficient and providing more value to the customer.

### 00:25:57 – Growing markets

**Martin Casado**

This is good, because that actually frames the problem nicely from the perspective of a single founder. You as an economist can look at a Darwinistic system of startups and, assuming you've got information, you could say something about it. But a founder doesn't have that information at all.

He doesn't know how the other ones are doing. They can do the best that they can. Because it's adaptive, every decision impacts the broader ecosystem. It's actually a very tough problem. I have noticed — and again, I would love to hear your thoughts on this — that often there are things that are bigger than the startup or any independent decision that actually impact stuff like defensibility.

The one that I've noticed to be the strongest is actually the growth of the market the company is in. Let me give you an example. If you're a startup and you don't know what you're doing, and you have no defensibility in the classic sense, and you're in a super fast-growing market, you'll probably do fine. The reason is very simple competitive dynamics, which is there's so much white space being created that it is irrational for two players to compete, because there are just new areas to go into. On the other hand, if the market is shrinking, it doesn't really matter how defensible you are. You're kind of in trouble a lot of the times.

So I'm just wondering how much of your model is not about this zero-sum equilibria, but the fact that you could be in these great markets versus not great markets.

**Andrey Fradkin**

Yeah.

**Martin Casado**

I'm sure you guys have a model for everything.

**Andrey Fradkin**

Yeah, we have a model for everything.

Just off the cuff, I don't quite agree with you that necessarily they're not going to compete with each other. I think about, let's say, customer agents. It seems like there's a lot of competition even though it's a growing market.

But I do think that if you have a very good team, and I think this is something… Well, sorry, we weren't talking about this yet. The reason why my gut was to argue against you is that you maybe are investing in the best founders in the world at Andreessen. But I know that there are thousands of startups that are all trying to do the same thing. So it's not empirically true that everyone's picking a different part of the space.

**Martin Casado**

Yeah, totally fair.

**Andrey Fradkin**

So what is the scarce resource? Generally, I think there should be something scarce that's allowing this one company to do well versus the other companies. Oftentimes, it's the talent of the founders, the network of the founders, plus —

**Martin Casado**

Well, capital tends —

**Andrey Fradkin**

Plus capital, which is very correlated with that. That allows them to carve out a piece of this growing market versus others. But I wouldn't say that everyone is optimally spreading out so that no one is fighting against each other there.

### 00:28:52 – AWS and platforms

**Martin Casado**

That's totally fair. I do come from a point where a lot of the discussion assumes that the market is stable, therefore there will be competition, when often there is not. Let me just give you a few examples.

People will ask, "Why didn't AWS kill all these infrastructure companies?" Or they'll ask, "Why didn't Anthropic kill all of these companies?" Can you think of a single company that AWS has put out of business?

**Andrey Fradkin**

Hmm.

**Martin Casado**

I don't know. I've been doing this for a decade in infrastructure, and I've never seen it happen ever.

Even though it's clearly got scale effects, network effects by your definition, it's competing in all of these markets. But it was in such a large market that was growing that people would find ways to differentiate. I've also found, and this is purely anecdotal, that I can't tell you how often we'll invest in companies, and then they think they're competing, and it's a real issue.

The chances they actually end up competing are so rare, because we tend to invest in growth markets. Over time, they kind of find their way. Everything you said is 100% fair. The only thing I will say is that the bias people tend to have is that there's actually more competition than there really is in growing markets, if you invest in growing markets.

**Andrey Fradkin**

That's probably true. I love the AWS example. Let me just go back to it for a second.

**Martin Casado**

Please.

**Andrey Fradkin**

It is also a platform, and I think one of the reasons —

**Martin Casado**

That's another one. Okay, keep going.

**Andrey Fradkin**

— that it's maybe not killing them is that at some point they decided that they were going to be a host to all these other great companies that are offering differentiated services. They're going to make it easier for their clients to access all this stuff.

That's because this is the classic "[Nature of the Firm](https://doi.org/10.1111/j.1468-0335.1937.tb00002.x)" stuff. Amazon can't do everything themselves. They just have a lot of organizational and practical constraints that mean that they can't clone every single product well, that they don't have the existing relationships with the clients. But if they create a platform where your, whatever, Snowflakes and whoever else are sitting on top, that's really valuable to them. As a result, we get this ecosystem where there's a lot of value to pass around.

**Martin Casado**

I'm so glad you brought that up, because we've identified concepts that I've personally found to be very useful. We've talked about the two-sided market, the marketplaces, the communication network effects. The platform effect is actually incredibly useful, especially for infrastructure founders to think about in defensibility, in an ecosystem and running the company. Is there any canonical reading on this?

**Andrey Fradkin**

My colleague, Andrei Hagiu, has [a bunch of HBR articles](https://hbr.org/2017/07/finding-the-platform-in-your-product) about this topic. I would guess that they're not specifically catered to the Amazon, the AWS-like setting.

**Martin Casado**

But the idea of a platform is, over time you evolve to a platform where you benefit by usage on top of it. So you optimize for the usage, which means that those that use it will also have to be successful. You kind of align incentives that way.

**Andrey Fradkin**

Yes. Microsoft is maybe the classic example of that platform.

**Martin Casado**

Oracle is another —

**Andrey Fradkin**

Classic.

**Martin Casado**

Example of this. SAP is another classic example. Good. Can we talk about data?

**Andrey Fradkin**

Yeah, let's talk about it.

### 00:32:30 – Data network effects

**Martin Casado**

Have you ever heard of the term "[data network effect](https://a16z.com/the-empty-promise-of-data-moats/)"?

**Andrey Fradkin**

I have.

**Martin Casado**

Do you think that's real?

**Andrey Fradkin**

In a narrow sense it's real, but I've never seen it be the true source of differentiation.

**Martin Casado**

There's this belief, and maybe this goes to the heart of the confusion. Let's assume that when you get a new user, that user brings some data that you didn't have before, and therefore your product is better and more useful to the next user. I think that's what people mean when they say "data network effect."

**Andrey Fradkin**

Maybe in a narrow sense, but that's such a broad definition. It literally includes every company in the world.

**Martin Casado**

So does your definition of network effects.

**Andrey Fradkin**

No, that's fair.

**Martin Casado**

It's my homage to you.

**Andrey Fradkin**

Fair enough.

**Martin Casado**

No, go ahead, sorry.

**Andrey Fradkin**

I think about how data is oftentimes used, let's say in advertising, where by collecting a lot of data on a user, you're able to serve targeted advertising. That's the magic of how Meta makes money, let's say. So I don't want to knock it as a business model, if that makes sense. But I agree that most of the time when people use that term, they're not referring to something —

**Martin Casado**

But even in that, collecting the data that makes targeting better, do you think that's actually having an impact on the business, as opposed to the fact that you have a two-sided marketplace of advertisers and users?

**Andrey Fradkin**

Yeah. I think that improvements in the algorithmic targeting by Meta have had a tremendous impact on its business.

**Martin Casado**

For defensibility purposes, I would assume it was the fact that you've got advertisers and users. For maybe unit economics, the targeting improves that, but maybe I'm just wrong.

**Andrey Fradkin**

I'd say the first-order thing is getting the users, and that's true in a lot of the examples we talked about. If the users like coming to you first, you can do a lot of great business things on top of that.

I actually think that there's a positive feedback loop between the quality of the advertising and the usage. If you have a bunch of crappy ads, the users don't like it. They notice it. It reduces their time on the platform. So it's actually a pretty strong tax on your network effects.

Now, if you start getting — Instagram people talk about this all the time — to where the ads are really relevant, people actually like seeing those ads. Maybe they don't just want to see those ads, but now, instead of getting in the way of your network effect, you're potentially even increasing it to some extent.

**Martin Casado**

Yeah. This feedback cycle, I don't know what you call it. A lot of people assume a feedback cycle is a network effect. These things are actually synonymous. In this case, you actually have a feedback cycle. But it could be the case with data, and I would argue it normally is, that the returns are so marginally small —

**Andrey Fradkin**

100%.

**Martin Casado**

— that just because you have a feedback cycle doesn't mean it's actually impacting the business in a meaningful way relative to other things.

### 00:35:43 – Google's tiny edge

**Andrey Fradkin**

There's [a great paper about competition in the search engine industry](https://nber.org/papers/w33410) between Bing and Google. What you can see is that the quality of the search results, the difference between the two, is very tiny. So there are these benefits from the fact that Google's a much bigger platform and has better data, but they're small from the user's point of view.

What's going on, in terms of why Google has such an advantage in this market? There also is just very little reason for users to switch to Bing. If they did, they're not that much worse off, but they won't. Therefore, all Google needs here is a little bit of an advantage.

One of the reasons that works is that this is a market where you get things for free. In other markets, where you can also compete on prices, these small differences then end up resulting in a very intense competition.

### 00:36:43 – Flywheels

**Martin Casado**

There's another term that gets bandied around, and I'm wondering if there's an economist opinion or definition on this one. That's "[flywheel](https://www.jimcollins.com/concepts/the-flywheel.html)."

**Andrey Fradkin**

No. That one's just —

**Martin Casado**

Is that not a thing?

**Andrey Fradkin**

The flywheel. Economists don't know what a flywheel is. It's just a network effect.

**Martin Casado**

Wherever it came from, it wasn't from economists.

Can I tell you my understanding of what the term "flywheel" means? Again, for me, there are no true definitions of words. It's what the working definition is. If somebody uses the term "flywheel," 50% of the time all they mean is a feedback cycle.

**Andrey Fradkin**

Yeah.

**Martin Casado**

It's whatever. There's a diagram, a circle thing. But there's actually an interesting concept for the other 50%.

For the other 50%, it's if you have multiple feedback cycles, you need some way to represent that momentum, because they will spin something. Think about almost an independent flywheel that has momentum. They're spinning that flywheel, and it's a way to aggregate these things and to speak about momentum.

**Andrey Fradkin**

It's about dynamics, maybe. That's one way to think about it.

**Martin Casado**

Yeah. Just imagine you have three things impacting, and you need to abstract into one flywheel that's getting spun. That will give you the sense. It's like the aggregate effect of a bunch of different network effects.

So this is not an economist thing. I assume you guys are to blame.

**Andrey Fradkin**

No, no. This one is someone else's fault.

**Martin Casado**

Okay, so don't use the term "flywheel."

### 00:38:13 – Foundation models

**Andrey Fradkin**

I'm curious in terms of defensibility. [You invested in World Labs](https://a16z.com/announcement/investing-in-world-labs/). What do you think was the defensibility there?

**Martin Casado**

World Labs is a foundation model company.

For foundation models, it's what I said before, which is this is a very new technology with a market that's growing incredibly rapidly. The leaders are able to get… It's kind of funny. It's actually a capital user flywheel.

I would argue that you've got the world experts, which is the talent one that you've said. You've got a growing market. You're able to get something out. Because it's so magical, you get used pretty quickly, which is able to attract more capital. That allows you to get the next one out.

In the case of World Labs, it was a very new mode. This happened with ElevenLabs, this happened with OpenAI. Of course, OpenAI and Anthropic, but the market's so large it can definitely bear two of them. With these new modalities, first movers tend to be able to aggregate a lot of capital and users because, in a way, AI solves a demand problem.

But the foundation models are almost a counterpoint to all this discussion on defensibilities, because if you actually stood back and looked at them, you'd be like, "What's defensible about OpenAI?" By the way, just so you know, you see how pernicious these discussions get. We've passed on so many companies that were great companies because we were worried about defensibility.

Think about all of the neoclouds, frontier model companies, neolabs. You're always worried about these things. I will tell you, it is also very dangerous to consider these things too early and in growing markets.

**Andrey Fradkin**

Yeah, for sure. I have a friend who's a VC who I remember was very vehemently arguing against Anthropic. He's like, "They're dead." This was a couple years ago. "Not defensible. It's not going to work."

**Martin Casado**

[Think about CoreWeave](https://fortune.com/2025/06/06/coreweave-stock-surge-250-percent-since-ipo-doubters-baffled-openai-microsoft-nvidia/). Everybody was like, "How? GPUs?" This is probably where being a VC in disruptive tech is a little bit different than the economist view of the world. If you invest in disruptive net new tech, it always precedes figuring out the business model anyway, right?

We didn't even know how to monetize the internet. Often it creates markets. So in a way, there's nothing to evaluate except for the tech itself, and that's just not an economics problem.

**Andrey Fradkin**

That's probably true. I think we have some intuitions about maybe the long run, but the intermediate run, all the stuff that happens in the middle, is much harder.

It might be true, by the way, that a lot of these foundation model companies — you see people making this argument even today — in the end, there's going to be a shakeout. That's what we see in lots of historical industries. In the auto industry, we have hundreds —

**Martin Casado**

Yeah, but isn't that also tautologically true?

**Andrey Fradkin**

Well, some industries —

**Martin Casado**

Obviously in the limit.

**Andrey Fradkin**

No. Some industries support a lot of players, some industries don't. The auto industry consolidated, for example.

**Martin Casado**

I see. Fair.

**Andrey Fradkin**

So it could be the case that in the foundation model industry, we're going to get a lot more consolidation going forward.

I mean, [World got acquired](https://newsroom.amd.com/news/amd-to-acquire-world-labs-to-advance-the-future-of-ai-compute) by Nvidia, right?

**Martin Casado**

AMD.

**Andrey Fradkin**

Oh, sorry, AMD. It might actually turn out — we could have this conversation in three years — that a lot of these foundation model companies that are doing quite well right now are going to lose that edge.

### 00:41:52 – Ignoring the models

**Martin Casado**

But what is it? Again, you're a card-carrying economist. You work with these models. To what extent do you believe this stuff is path-dependent versus you can infer it just by looking at the initial conditions? Does the question make sense?

**Andrey Fradkin**

Yeah. Well, I have friends who are professional investors. I'm not a professional investor, right? But sometimes I think about investing in companies that I have, and it's really hard. I don't think I have some unique ability to predict which companies are going to be successful. If you're an economist and you think that your models are going to tell you what companies to invest in —

**Martin Casado**

I see. So that's —

**Andrey Fradkin**

I think you're an idiot.

**Martin Casado**

Okay, great. A lot of people believe that this discourse means that you can sit and look at a company and determine the outcome. What you're saying is it can help you reason about different things, or potential paths, or probable paths, or maybe how you adjust things. But it's not predictive in the classic sense.

I will tell you, in 10 years of investing in hundreds of deals, the number one mistake we have made is coming up with these basic models and thinking somehow that predicts the future. Especially in disruptive tech, where the laws of physics change as the tech gets rolled out.

**Andrey Fradkin**

But surely most models are imperfectly predictive, right? When you guys are making decisions about what companies to invest in, presumably you're doing better than chance. So there might be some signals. I'm sure you've missed a lot of good companies.

**Martin Casado**

But that's what I'm saying. The way to do it is to ignore the models, is what I'm telling you. The mistakes we made are when we take these models built out of economic competition and we apply them too early. It totally makes sense if you have an active market, but technology changes markets and it creates markets.

The business model evolves over time. You can't look at an early company and somehow derive a useful model, just because it doesn't exist yet.

Does that make sense? One of the big mistakes of the investing community, and I have done this many times myself, is we will look at something like an early CoreWeave, or whatever it is, and we're like, "Well, this stuff isn't defensible." In the limit, maybe that is the case, but the amount of value that creates between now and then just makes it such a silly thing to consider to begin with.

**Andrey Fradkin**

For sure, yeah. I agree with you. Especially when you have a new [general purpose technology](https://www.nber.org/papers/w4148), we have no idea what the final business model's going to be.

### 00:44:36 – When to call an economist

**Martin Casado**

When do you normally get involved with companies? At what stage are they like, "I need an economist to come help us reason through things"?

**Andrey Fradkin**

It's interesting, a lot of companies don't call economists. Maybe you guys should call us more.

**Martin Casado**

Listen, I would love it if you could come and help us reason through these things. But I'm trying to actually get a sense of when you think is the right time.

**Andrey Fradkin**

Yeah. For me, how I think companies should do it is once you have substantial user data, and if you're a company that's a more complicated business model than just producing widgets, so if you are a platform of some sort, a marketplace of some sort, I think quite early there can be a lot of value.

A lot of companies bring in economists not to help with the business, but to do PR, essentially. That is something that's very frustrating to me, because a lot of people who are chief economists have a second hat as politicians. I think that's very valuable for those companies, but it's a very different type of role than trying to figure out how to make the business work better.

**Martin Casado**

Yeah. Just the last thing I want to touch on very quickly, which is I do think there's a gap between you and me and what's happening on the ground, and the economist view. It's something that's very important to bridge. There's a lot of value the economists provide.

I would love to know to what extent is the discourse within the economist community about bridging that gap on the early stage, or is it not? You see it in business schools, but for classic economists, I find it very rare.

**Andrey Fradkin**

Yeah. Well, I don't want to say. I sit in a business school.

Economists have very different interests. Your classic economist in the econ department is very interested in doing very deep intellectual work that substantially advances our knowledge of the economy, whether that's the macro economy, whether that's making policy. But they're rarely in a position to even advise companies. Most economists don't spend a lot of time thinking about entrepreneurship, if that makes sense. But there's a community of economists who do.

**Martin Casado**

Well, listen, hopefully I can rope you into working with me to come up with some incredibly basic rules —

**Andrey Fradkin**

Yeah, let's chat about it.

**Martin Casado**

— that are a massive, embarrassing distillation of the heady stuff you think about, that we can make available to founders, because it is very useful. Thank you so much for showing up.

**Andrey Fradkin**

Thank you. It was a lot of fun.

**Martin Casado**

Okay. We have four minutes. Anything else you want to cover, since… I thought that was a great discussion.

**Andrey Fradkin**

Yeah. That was fun.

**Martin Casado**

Super fun. By the way, if we ever did want to literally just go back on a Word doc and come up with 4-5 concepts, it will become something people use all the time. Our platform is so big, and people want this stuff so bad.

**Andrey Fradkin**

Yeah, let's do it. I'm curious: let's say I came in as an economist. What would be helpful?

**Martin Casado**

Well, there are two things. There's you not coming in as an economist, and it's just basic concepts people can use to have the conversation. Then there's you just coming in as an economist. Listen, we have all the top companies in the world, and all of them have very key questions, mostly empirical, of "What do I measure to make the decision?"

By the way, this is literally everybody. So, inasmuch as you're happy to sit down… They have really smart teams of people. These are huge companies.

**Andrey Fradkin**

No, of course.

**Martin Casado**

And you're like, "Hey, listen, measure these three things. Let's answer these questions," a pragmatic, empirical, applied approach would be super valuable.

If it's something you're ever interested in, we'd love to engage.

**Andrey Fradkin**

I would love to try it out. I'm curious how it'd work.

**Martin Casado**

Cool.

## Suggested links (review)

- 00:03:29 “the number of pairs of things in a network grows superlinear” → [Metcalfe's law (Metcalfe, 'Metcalfe's Law after 40 Years of Ethernet', IEEE Computer 2013)](https://www.gwern.net/doc/economics/automation/metcalfes-law/2013-metcalfe-2.pdf) (low: Unnamed concept stated (value ~ number of pairs, n^2). No open publisher page found (IEEE paywalled, DOI 10.1109/MC.2013.374; no ieeexplore URL surfaced); the o)
- 00:03:29 “people talked a lot about it in the early, like 1900s” → [Theodore Vail / AT&T annual reports (1907-1910), 'One Policy, One System, Universal Service'](https://business.columbia.edu/sites/default/files-efs/imce-uploads/CITI/Working%20Papers/Working%20Papers%20U/Universal%20Service%20in%20Telephone%20History%20A%20Reconstruction.pdf) (low: Could not find the AT&T annual report text itself (1907/1908/1910). This Columbia CITI working paper (Mueller, 'Universal Service in Telephone History: A Recons)
- 00:15:01 “I forget what it's called now” → [Unnamed power-tool sharing startup (likely Neighborrow / SnapGoods)](https://entrepreneur.com/growing-a-business/is-the-sharing-economy-high-over/271692) (low: Speaker forgot the name; candidates are Neighborrow (founder: 'run into the ground') and SnapGoods. This Entrepreneur piece on sharing-economy failures covers N)
- 00:24:42 “the market feedback loop will kind of allow the, some firms to grow and others not” → [Armen Alchian, "Uncertainty, Evolution, and Economic Theory" (JPE 1950)](https://econpapers.repec.org/RePEc:ucp:jpolec:v:58:y:1950:p:211) (low: Market selection of efficient firms under uncertainty is Alchian's argument; Andrey states it without naming it. Gestural, so suggested. Publisher DOI page (10.)
- 00:32:37 “In a narrow sense it's real” → [Hagiu & Wright, "When Data Creates Competitive Advantage" (HBR, Jan-Feb 2020)](https://hbr.org/2020/01/when-data-creates-competitive-advantage) (medium: Andrey's colleague's HBR cover story on exactly when data learning yields defensibility. Not pointed at in this sentence, so suggested; editor could instead use)
- 00:39:00 “ElevenLabs” → [ElevenLabs](https://elevenlabs.io/) (medium: Passing mention as a new-modality first mover; official homepage. Suggested only because it is a convenience link. (Timestamp approximate: inside the 00:38:23 t)
- 00:40:51 “there's going to be a shakeout” → [Steven Klepper, "Firm Survival and the Evolution of Oligopoly" (RAND Journal 2002)](https://econpapers.repec.org/RePEc:rje:randje:v:33:y:2002:i:spring:p:37-61) (medium: The canonical study of industry shakeouts, with autos as the lead case (Andrey's example). Andrey does not point at a specific paper, so suggested. Alternative )
- 00:41:52 “path-dependent” → [W. Brian Arthur, "Competing Technologies, Increasing Returns, and Lock-In by Historical Events" (Economic Journal 1989)](https://ideas.repec.org/a/ecj/econjl/v99y1989i394p116-31.html) (low: Founding paper on path dependence under increasing returns, i.e. outcomes not predictable from initial conditions. Martin only names the concept; suggested. Run)

<!-- DECISIONS LOG — a16z: Martin Casado & Andrey Fradkin on defensibility (edited 2026-11-30)

SOURCE: Descript-style verbatim RTF ("EP - Andrey Fradkin and Martin (1)"), 48:41, 281 turns, 9,904 words.
Per-turn [HH:MM:SS] plus mid-sentence minute markers; no producer headers (only the \fs48 filename title).
Heavy interleaving: the listener's backchannels spliced into the speaker's sentence ("switch- Yeah ... To Bing").

MECHANICAL (scripts/fradkin_casado/): clean_fradkin_casado.py removed 55 plain backchannel splices, uh/um with
their pause-commas, stutters and immediate repeats; merge_turns.py dropped 43 backchannel-only turns that split one
speaker's thought (281 -> 195 turns). Fixed a stutter-regex bug inherited from the Cowen/Imas script that cut "that's-"
to "that'" (one hit here; checked that the Cowen/Imas edit was not affected).
Fixes: Andrey (raw "Andre"), Andrei Hagiu (raw "Andre Hajdu"; BU colleague), ElevenLabs, neoclouds, neolabs,
superlinearly, "World Labs is" (raw "World Lab's").

EDIT: 4 parallel agents, targeted edits only. 9,904 -> 7,650 words (77%; the raw is fully verbatim: 146 um/uh,
"you know" 10 per 1,000). Rates per 1,000, cleaned -> final: And/So/But 23.9 -> 8.0; "I think" 8.3 -> 3.4;
"you know" 10.2 -> 0.3; filler "like" 7.6 -> 0; "kind of" 6.0 -> 0.7; "I mean" 3.4 -> 0.3.
Dropped-content check: every source sentence's content words are present in the edit (scripts/fradkin_casado/coverage.py,
0 flagged overall and 0 in the 00:40-00:44 stretch one agent replaced as a block).

ORCHESTRATOR: removed the flywheel echo turns (00:36:54-00:37:01: a repeated "Is that not a thing?" and a repeated
"It's just a network effect"); turned nine dangling turn-final dashes into full stops or dropped the fragment;
"three or four things" -> "3-4 things" and "four or five concepts" -> "4-5 concepts" (range rule); "..." -> "…".
"world got acquired by Nvidia" -> "World got acquired" (World Labs; AMD's announced acquisition, linked).

STYLE AUDIT: em-dash 3.66 (inside the 0.88-4.36 range, above the 0.99 recency median: 25 of 29 mark a genuine
cut-off between speakers in a crosstalk-heavy conversation); ellipsis 0.92 (7 real trail-offs); colon 0.13 under
range (the source has none; not manufactured).

SECTIONS: 16 for 49 minutes, on the a16z production team's published chapter boundaries (their video times run
~53 s ahead of the transcript's; each chapter checked against the turns). Titles shortened to house style.
00:12:09 is interpolated from the raw's 00:12:00 minute marker (it matches the production chapter exactly).
First delivered with 7 sections; re-sectioned 2026-11-30 at the editor's request.

EAR-CHECKS (unresolved, listed for the editor):
- 00:00:00 "Professor Fradkin": raw "Professor Frybarger". 00:00:08 "Dr. Even better.": maybe "Dre."
- 00:05:12 "maybe a third of them are referring to… very general.": a word may be lost under the overlap.
- 00:05:48 "With users, right?": "right?" given to Martin (judgment call).
- 00:10:54 "I think that's an interesting investment, right?" (Andrey, teasing about a16z's Clubhouse round) /
  Martin "No, yeah. Please.": attribution by context.
- 00:16:46 "Maybe we haven't talked about data much, but we'll talk about data.": the second half may be Martin's.
- 00:19:18-00:19:37 "Yeah, exactly. Of course." / "We can.": may be Martin's "Of course we can."
- 00:23:37 "an adaptive control loop system that's equilibria": maybe "that seeks equilibria".
- 00:25:57 "at all": may be Andrey's interjection. 00:29:26 a stray "No." deleted (may be Andrey answering).
- 00:32:23 "Classic." given to Andrey as a completion of Martin's "Oracle is another —".
- 00:35:09 "These things are actually synonymous.": context suggests "not synonymous"; left as spoken.
- 00:40:18 "How? GPUs?" (raw "how GPUs?").
- 00:42:32 "I think you're an idiot.": read as Andrey finishing his own sentence after Martin's "I see. So that's —".
- 00:42:08 "investing in companies that I have": something may be missing after "have".
- 00:47:54 "Then there's you just coming in as an economist": "Then there's" supplied (raw trails off "econ...").
-->

<!-- LINK LOG (a16z primary-source policy; 2 research agents; check_links.py: 21 URLs, 0 failing; every URL
verified by search listing because this environment cannot fetch the sites)
INLINE    00:00:00 [Professor Fradkin] -> https://www.bu.edu/questrom/profiles/andrey-fradkin (post, high; search)
INLINE    00:00:43 [Justified Posteriors] -> https://empiricrafting.substack.com/podcast (podcast, high; search)
INLINE    00:03:29 [an economist at Bell Labs] -> https://ideas.repec.org/a/rje/bellje/v5y1974ispringp16-37.html (unnamed-source, high; search)
INLINE    00:05:35 [It's externalities.] -> https://ideas.repec.org/a/aea/aecrev/v75y1985i3p424-40.html (paper, medium; search)
INLINE    00:08:01 [interaction network effects, and then there are, like, membership network effects] -> https://econpapers.repec.org/RePEc:bla:randje:v:37:y:2006:i:3:p:645-667 (paper, medium; search)
INLINE    00:10:54 [Clubhouse is a great example] -> https://www.cnbc.com/2023/04/27/clubhouse-layoffs-app-reached-4-billion-valuation-during-pandemic.html (news, high; search)
INLINE    00:10:54 [I think that's an interesting investment] -> https://fortune.com/2021/04/19/andreessen-horowitz-leads-yet-another-round-in-clubhouse/ (unnamed-source, medium; search)
INLINE    00:16:46 [I wrote the first paper about OpenRouter] -> https://arxiv.org/pdf/2504.15440 (paper, high; search)
INLINE    00:16:46 [OpenRouter] -> https://openrouter.ai/ (product, high; map)
INLINE    00:17:38 [two-sided marketplaces] -> https://academic.oup.com/jeea/article-abstract/1/4/990/2280902 (paper, medium; search)
INLINE    00:19:37 [we're big investors in GitHub] -> https://a16z.com/2012/07/09/software-eats-software-development-2/ (announcement, high; search)
INLINE    00:23:04 [what is the difference between the price that you charge and your costs] -> https://dx.doi.org/10.2307/2967480 (unnamed-concept, medium; search)
SUGGESTED 00:03:29 [the number of pairs of things in a network grows superlinear] -> https://www.gwern.net/doc/economics/automation/metcalfes-law/2013-metcalfe-2.pdf (unnamed-concept, low; search)
SUGGESTED 00:03:29 [people talked a lot about it in the early, like 1900s] -> https://business.columbia.edu/sites/default/files-efs/imce-uploads/CITI/Working%20Papers/Working%20Papers%20U/Universal%20Service%20in%20Telephone%20History%20A%20Reconstruction.pdf (unnamed-source, low; search)
SUGGESTED 00:15:01 [I forget what it's called now] -> https://entrepreneur.com/growing-a-business/is-the-sharing-economy-high-over/271692 (unnamed-source, low; search)
SUGGESTED 00:24:42 [the market feedback loop will kind of allow the, some firms to grow and others not] -> https://econpapers.repec.org/RePEc:ucp:jpolec:v:58:y:1950:p:211 (unnamed-concept, low; search)
INLINE    00:30:35 [the classic nature of the firm stuff] -> https://doi.org/10.1111/j.1468-0335.1937.tb00002.x (paper, high; prior)
INLINE    00:31:50 [a bunch of HBR articles] -> https://hbr.org/2017/07/finding-the-platform-in-your-product (essay, medium; search)
INLINE    00:32:30 [data network effect] -> https://a16z.com/the-empty-promise-of-data-moats/ (essay, high; search)
SUGGESTED 00:32:37 [In a narrow sense it's real] -> https://hbr.org/2020/01/when-data-creates-competitive-advantage (essay, medium; search)
INLINE    00:35:43 [a great paper about competition in the search engine industry] -> https://nber.org/papers/w33410 (unnamed-source, high; search)
INLINE    00:36:43 [flywheel] -> https://www.jimcollins.com/concepts/the-flywheel.html (essay, medium; search)
INLINE    00:38:13 [you invested in World Labs] -> https://a16z.com/announcement/investing-in-world-labs/ (announcement, high; search)
SUGGESTED 00:39:00 [ElevenLabs] -> https://elevenlabs.io/ (product, medium; search)
INLINE    00:40:18 [Think about CoreWeave] -> https://fortune.com/2025/06/06/coreweave-stock-surge-250-percent-since-ipo-doubters-baffled-openai-microsoft-nvidia/ (news, medium; search)
SUGGESTED 00:40:51 [there's going to be a shakeout] -> https://econpapers.repec.org/RePEc:rje:randje:v:33:y:2002:i:spring:p:37-61 (unnamed-source, medium; search)
INLINE    00:41:29 [world got acquired] -> https://newsroom.amd.com/news/amd-to-acquire-world-labs-to-advance-the-future-of-ai-compute (announcement, high; search)
SUGGESTED 00:41:52 [path-dependent] -> https://ideas.repec.org/a/ecj/econjl/v99y1989i394p116-31.html (unnamed-concept, low; search)
INLINE    00:44:27 [general purpose technology] -> https://www.nber.org/papers/w4148 (paper, medium; search)
Not found: the Casado-Fradkin network-effects thread on X (00:02:11); AT&T's early annual reports (telco origin of
"network effect"); an IEEE page for Metcalfe's 2013 article.
-->
