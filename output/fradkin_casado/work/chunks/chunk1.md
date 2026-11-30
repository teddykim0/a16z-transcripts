**Martin Casado** {00:00:00}

Andrey, thanks so much for being with us. Do people call you Professor Fradkin?

**Andrey Fradkin** {00:00:06}

You can call me that. You can call me Dr. Dre.

**Martin Casado** {00:00:08}

Dr. Even better. Well, let's start. So we're going to be talking about defensibility. The goal for both of us is to try and come up with a working vernacular for people in startups and in companies. It's a big task, because I feel like economists have lots of discussions on defensibility, and startups have lots of discussions on defensibility, and very rarely do we try to reconcile these things.

That's our goal here. To start, it'd be great to just get the long-form version of your background, if you're open to it.

**Andrey Fradkin** {00:00:43}

Yeah, for sure. I'm a trained economist. I got my PhD at Stanford, and I've been in academia since. I'm a business school professor at Boston University, and I'm visiting Stanford at the moment. In addition to my academic work, I've worked with a variety of companies, such as Airbnb, Amazon, Meta and others, on research and non-research things. I also have a podcast, *Justified Posteriors*.

**Martin Casado** {00:01:09}

It's really good, by the way. For those that don't know it, listen to it. It's very good.

**Andrey Fradkin** {00:01:13}

Thanks. That's my high-level background. I'm really interested in, I guess, the economics of AI, but also the economics of platforms and network effects.

**Martin Casado** {00:01:24}

To what extent do you think about defensibility as part of your actual professional work?

**Andrey Fradkin** {00:01:32}

It's really important. A lot of people in my field are motivated oftentimes not by being entrepreneurs themselves, but by helping policymakers and regulators make good decisions about, in particular, antitrust, but also other regulations. In order to do that well, you have to understand, "Well, why is this company doing so well? Is it because it has a lot of power and it's abusing it, or is it innovating?" How do we measure these things in practice? Then how do we bring that evidence to the policy?

**Martin Casado** {00:02:11}

Actually, the reason we're here is because you and I were discussing network effects on Twitter, on X. I actually think it's a good microcosm of what we're going to talk about. I was bellyaching, as I do, that there's no consensus for the definition of network effect. Then you very correctly pointed out, "Yes, there is a formal definition." Then I groused, "Yeah, maybe there is a formal definition, but that's not what anybody uses." Now here we are.

So maybe let's start with trying to discuss what is a network effect and what does it mean. What is your definition of a network effect?

**Andrey Fradkin** {00:02:54}

My definition of network effect is that as there are changes in the number and types of users of a product or service, the value of it changes.

A classic example could be Facebook. Facebook would be useless if you're the only person on Facebook, and Facebook is very useful if all your friends are on Facebook. Same thing with messaging apps, and a version of that is also true with marketplaces, for example. So those are classic network-effects-type businesses.

**Martin Casado** {00:03:29}

Let's just dig into the history a little bit, because the whole point of this line of inquiry is I actually want to bring us back to the working definition of it. The term "network effect," as far as I can tell, came from the telcos. People talked a lot about it in the early 1900s, but it really came into prominence in the 1970s from an economist at Bell Labs.

At the time, it was used to describe things where there was an interaction between nodes of a network, whether that's users or cities on a highway or stops on a train station. There are very specific interactions between users. Even more specifically, the number of pairs of things in a network grows superlinearly to the number of things on it.

As a result, you had this tendency towards natural monopolies, because if I have a bigger network than you, my value grows faster than yours. Now, your definition didn't include any of this. It was much more generic. Do you view this original description as a network effect, not a network effect, a subset of a network effect, or...?

**Andrey Fradkin** {00:04:45}

Yeah, it's a subset of a network effect. I think the economics definition includes both positive and negative network effects. A classic negative network effect could be congestion. If there are too many people on the road, it becomes less useful to use it. For most of the major networks that we can think about, there are also potentially congestion effects. Which one of those is bigger really depends on the setting.

**Martin Casado** {00:05:12}

Maybe you and I can just problem-solve a little bit. I will tell you, if a founder walks in here and you and I are talking, and they say the term "network effect," maybe a third of them are referring to... very general.

Maybe the first question would be, I don't think anything you've said has anything to do with networks. So I think it's a bad name to begin with. That's not a network. Maybe —

**Andrey Fradkin** {00:05:35}

It's externalities.

**Martin Casado** {00:05:36}

Yeah. Right. It's basically a word for how value changes with scale, right?

**Andrey Fradkin** {00:05:46}

Not just scale. With who else is on that.

**Martin Casado** {00:05:48}

With users, right? Oh, so it's just users.

**Andrey Fradkin** {00:05:51}

Yeah. With scale, it would mean that if you're just a bigger business, the value increases. But that bigness could come from, let's say, you have more store locations, and that could make your business higher utility for the users, but that's not really a network effect.

**Martin Casado** {00:06:08}

Or you could have more customers. Well, are customers users in this case?

**Andrey Fradkin** {00:06:12}

Yeah, customers are users.

**Martin Casado** {00:06:13}

If I have more customers, and therefore I have the ability to negotiate my COGS down, is that a network effect in your world?

**Andrey Fradkin** {00:06:22}

Usually not. That's usually something about the supply side of the business.

**Martin Casado** {00:06:28}

Even though it scales with more users? Because you get —

**Andrey Fradkin** {00:06:30}

Yes, because it's not that your utility is directly a function of those users. It's that the scale of the business allows them to negotiate more effectively.

**Martin Casado** {00:06:40}

I honestly just want to understand, because I haven't had the opportunity to actually pick your brain on this. Let's say every time I get a new user, they find a bug, and I fix that bug. Is that a network effect? Because that clearly increases the value of the product.

**Andrey Fradkin** {00:06:56}

In the generic sense of a network effect, I think that is a network effect. My mind naturally just goes to, "Well, are we going to eventually exhaust all the important bugs?"

**Martin Casado** {00:07:10}

Not in the software.

**Andrey Fradkin** {00:07:11}

Well, not yet. Maybe not in source. The other thing I'm always thinking about is diminishing network effects. You might get a lot of benefit from catching the five biggest bugs, but now when we're getting to user number million, the bug that they find might be so unimportant that it's not that relevant to the decision.

**Martin Casado** {00:07:32}

I definitely want to get to the increasing and decreasing. Before that, I want to pick on this network effect. What do you call it when the interaction of the users actually changes the value, as opposed to just the addition of a user? What's the word for that?

**Andrey Fradkin** {00:07:48}

I think there's —

**Martin Casado** {00:07:50}

I would say GitHub, social networking, actually have network effects. But if you've already used that term, do we have another?

**Andrey Fradkin** {00:08:01}

I think there are interaction network effects, and then there are membership network effects. You might get a benefit just from the fact you're all together in this network. You can also get additional benefit depending on how much you use it, and that's more of an interaction effect. But I agree with you, they're both network effects.

**Martin Casado** {00:08:22}

By the way, I don't even care about syntax. I literally think just the concepts. One thing we just get out of this discussion is, what are the concepts that are important for somebody listening to learn?

In my experience, it's actually very important to distinguish between something where it scales superlinearly, like the interactions between users, versus not. I presume this is a distinction that's very important from the economist side.

**Andrey Fradkin** {00:08:53}

Yeah, with one caveat, in that you're using the word "superlinearly" in literally the networking sense, like the number of connections is increasing superlinearly.

**Martin Casado** {00:09:06}

Yeah. Guilty, as a networking guy.

**Andrey Fradkin** {00:09:08}

Yeah. Economists are going to say that there's a utility function, and the utility function is a function of the number of interconnections. But it could be very greatly diminishing. It's not required for there to be market power or a natural monopoly for there to be superlinearity at scale. Even if it's a constant scale better than the next-best network, it's going to be able to charge a lot more than the next.

**Martin Casado** {00:09:37}

For the people that are listening that are either execs in companies or founding, what do you think are the basic concepts? Independent of the term "network effect," but within this milieu of ideas behind this term, what do you think are the basic concepts they should be thinking at when reasoning through defensibility and ability to have price control, or whatever the impact is here to the business?

**Andrey Fradkin** {00:10:06}

Just clarifying, defensibility in general or related to the interaction effects?

**Martin Casado** {00:10:12}

Well, most people use the term "network effect" in practice, on the ground, because it implies some level of defensibility, which implies some level of price control, some level of protection, et cetera. So I'm just assuming that the reason people use this is broadly about defensibility. My question to you is, we can call it network effect or whatever we want, but what are the key things to consider in this conversation for a founder?

By the way, my next question is going to be, can you actually, realistically reason to this stuff, even if you're considering it? But that's after that.

**Andrey Fradkin** {00:10:54}

One of the reasons that network effects are very interesting is that there are what we call multiple equilibria. If you just create a website, let's say we go back in time and you're Mark Zuckerberg and you created Facebook and there's no one on it, it's useless. Then you get to some level of scale, and the question is, what level of scale is required? All of a sudden it becomes really useful. As an entrepreneur, you should be thinking about, "What does that mean for the type of business that I'm trying to do? At what scale does the magic happen?" That's one way to think about it.

Oftentimes, I think a mistake that founders make is they assume that at scale they're going to get magical network effects, and then they spend a ton of money on user acquisition. They finally get all those users onboarded, but the network effects are not that big, and users generally can leave. If they're not staying on your network all the time, then the network effects fail to materialize. Clubhouse is a great example. I think that's an interesting investment, right?

**Martin Casado**

No, yeah. Please.

**Andrey Fradkin**

Clubhouse, for those who don't remember spending too much time on Twitter during COVID, was a group voice chat network where people had channels. They could start their own channels, and then a bunch of people would be talking about a particular topic. There'd be topic themes and so on. During COVID, there was a burst where a lot of people were using it, and then it slowly faded away.

Just thinking through that, you would think that this has some of the features of a WhatsApp or something. It's a kind of communication app, and we know that those have network effects. But —
