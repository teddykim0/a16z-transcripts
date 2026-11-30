**Martin Casado** {00:00:00}

Andrey, thanks so much for being with us. So do people call you Professor Fradkin?

**Andrey Fradkin** {00:00:06}

You can call me that. You can call me Dr. Dre.

**Martin Casado** {00:00:08}

Dr. Even better. Well, let's start. So we're going to be talking about defensibility. The goal for both of us is to try and come up with a working vernacular for, you know, people in startups and in companies, which, you know, it's a big task because I feel like, you know, economists have lots of discussions on defensibility, and startups have lots of discussions on defensibility, and, like, very rarely do we try to reconcile these things.

So that's kind of our goal here. But to start, it'd be great to just kind of get the long form version of your background, if you're open to it.

**Andrey Fradkin** {00:00:43}

Yeah, for sure. So I'm a trained economist. I got my PhD at Stanford, and I've been in academia since. I'm a business school professor at Boston University, and I'm visiting Stanford at the moment.

And then in addition to my academic work I've worked with a variety of companies such as Airbnb, Amazon, Meta, and others on research and non-research things. And then I also have a podcast, "Justified Posteriors."

**Martin Casado** {00:01:09}

It's really good, by the way. For those that don't know it, listen to it. It's very good.

**Andrey Fradkin** {00:01:13}

Thanks.

So yeah, so that's kind of my high level background, and I'm really interested in, I guess, the economics of AI, but also the economics of platforms and network effects. Yeah.

**Martin Casado** {00:01:24}

And to what to what extent do you think about defensibility as part of, like, your actual professional work?

**Andrey Fradkin** {00:01:32}

It's really important. I think a lot of people in my field, they're motivated oftentimes not by being entrepreneurs themselves, but by helping policymakers and regulators make good decisions about in particular antitrust, but also other regulations. And in order to do that well, you have to understand, well, why is this company doing so well?

Is it because it has a lot of power and it's abusing it, or is it innovating? How do we measure these things in practice? And then how do we kind of bring that evidence to the policy?

**Martin Casado** {00:02:11}

So I think a good place for us to start is... Actually, the reason we're here is because you and I were discussing network effects on Twitter, on X.

And I actually think it's a good microcosm of what, of what we're going to talk about, which I was, I was bellyaching as I do about there's no kind of consensus for the definition of network effect. And then you very correctly pointed out, yes, there is a formal definition. And then I groused that, yeah, maybe there is a formal definition, but that's not what anybody uses, and now here we are.

And so maybe let's start with kind of like trying to, like, discuss what is a network effect and what does it mean. So what is your definition of a network effect?

**Andrey Fradkin** {00:02:54}

My definition of network effect is that as there are changes in the number and types of users of a product or service The value of it changes.

So a classic example could be Facebook. Facebook would be useless if you're the only person on Facebook, and Facebook is very useful if all your friends are on Facebook, and same thing with messaging apps, and a version of that is also true with marketplaces, for example. So those are kind of classic network effects type businesses.

**Martin Casado** {00:03:29}

Let's just dig into the history a little bit, because the whole point of this line of inquiry is I actually want to I want to, like, bring us back to the working definition of it. So the term network effect as far as I can tell, came from the telcos. There were... Like, people talked a lot about it in the early, like 1900s, but, like, it really came into prominence in the 1970s from an economist, an economist at Bell Labs.

And at the time, it was used to describe things that there was an interaction between nodes of a network, whether that's users or that's cities on a highway or stops on a on a train station. So, like, there's a very specific, you know, interactions between users and even more specifically, the number of pairs of things in a network grows superlinear to the number of things on it.

And so, as a result, you kind of had this tendency towards natural monopolies because if I have a bigger network than you, then it's, you know, my value grows faster than yours. Now, your definition didn't include any of this. It was kind of a much more generic. So do you, do you view this original description of, as a network effect, not a network effect, a subset of a network effect, or...?

**Andrey Fradkin** {00:04:45}

Yeah, it's a subset of a network effect. I, and I think the economics definition includes both positive and negative network effects. So a classic negative network effect could be congestion. Right. Right? If there are too many people on the road It becomes less useful to use it. And we can think of, you know, for most of the major networks that we can think about, there could, there are also potentially congestion effects.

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

Yeah. So with scale it would mean like if you're just a bigger business, the value increases, but that bigness could come from, let's say you know, you have more store locations and that could make your business higher utility for the users, but that's not really a network effect.

**Martin Casado** {00:06:08}

Or you could have more cust well, you are customers users in this case?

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

And I fix that bug. Is that a network effect? Because that clearly increases the value of the product.

**Andrey Fradkin** {00:06:56}

Okay. So that, I think that in the generic sense of a network effect, I think that is a network effect.

I think my mind naturally just goes to, well, are we going to eventually going to exhaust all the important bugs? In that Not

**Martin Casado** {00:07:10}

In the software.

**Andrey Fradkin** {00:07:11}

Well, not yet. Maybe not in source. So it's a question of, so the other thing I'm always thinking about is like diminishing network effects. So you might get a lot of benefit from catching the five biggest bugs, but now when we're like getting to user number million, the bug that they find might be so unimportant Yeah

It's not that relevant to the decision.

**Martin Casado** {00:07:32}

So I, well, I definitely want to get to like the increasing and decreasing. Yeah. Before that, I want to, I want to pick on this network effect Effect. So what do you call it when users like the interaction of the users actually changes the value as opposed to just the addition of a user?

Like, what's the word for that?

**Andrey Fradkin** {00:07:48}

I think there's-

**Martin Casado** {00:07:50}

Like I would say GitHub- I think there's like- ... Social networking actually have network effects But like, if you've already used that term, do we have another?

**Andrey Fradkin** {00:08:01}

I think there interaction network effects, and then there are, like, membership network effects.

So you might get a benefit just the fact you're all together in this network, and then the-- you can also get additional benefit depending on how much you use it, and that's kind of more of an interaction effect. But I agree with you, they're not, they're both network effects. Yeah.

**Martin Casado** {00:08:22}

Okay. And then by the way, I don't even care about syntax.

Yeah. I literally think just the concepts, like one thing we just get out of this discussion is like what are the concepts that are important for somebody listening to learn?

**Andrey Fradkin** {00:08:33}

Mm-hmm.

**Martin Casado** {00:08:34}

And in my experience, it's actually very important to distinguish about between something where it scales superlinearly, like the interactions between users versus not.

Is that... And I presume this is a distinction that's very important from the economist side.

**Andrey Fradkin** {00:08:53}

Yeah. So with one caveat, in that I think you're using the word superlinearly in like the literally the networking sense, like the number of connections is increasing superlinearly.

**Martin Casado** {00:09:06}

Yeah.

Guilty as a-

**Andrey Fradkin** {00:09:07}

Yeah ... As

**Martin Casado** {00:09:08}

A networking guy.

**Andrey Fradkin** {00:09:08}

Yeah. And then economists are going to put, they're going to say that there's a utility function, and the utility function is a function of those number of interconnections.

But it could be very greatly diminishing. Yeah. And it's not required for there to be you know, like market power or a natural monopoly for there to be super linearity at scale.

Yeah. It just like even if it's a constant scale better than the next best network, it's going to be able to charge a lot more than the next.

**Martin Casado** {00:09:37}

Yeah. Yeah. How would you, for the, for the people that are listening that are either in execs in companies or founding, what do you think are the basic concept, independent of the term network effect- Mm-hmm

But like within this melu of ideas behind this term, what do you think are the basic concepts they should be thinking at when reasoning through defensibility and, you know, ability to have price control or, you know, whatever the impact is here to the business?

**Andrey Fradkin** {00:10:06}

Yeah. So just clarifying, like defensibility in general or related to the

**Martin Casado** {00:10:12}

Interaction effects?

Well, I guess, I mean, the I mean, the reason to have... Most people use the term network effect In practice on the ground because it implies some level of defensibility which implies some level of price control, some you know, some level of protection, et cetera. So I'm just assuming that, like, the reason people use this Mm-hmm

Is broadly about defensibility. And so my question to you is if, we can call it network effect or whatever we want, but like what are the key things to consider in this conversation for a founder? By the way, my next question is going to be, can you actually reason, realistically reasons to this stuff- Yes.

Yeah ... Even if you're considering it. But that, you know after that, yeah.

**Andrey Fradkin** {00:10:54}

Yeah. So I think one of the reasons that network effects are very interesting- is that there are what we call multiple equilibria. If you just create a website, let's say we go back in time and you're Mark Zuckerberg and you created Facebook and there's no one on Yeah

It's useless. And then you get to some level of scale, and then the question is what level of scale is required? And all of a sudden it becomes really useful. And then as a, an entrepreneur, you're, you should be thinking about, like, what does that mean for the type of business that I'm trying to do?

At what, at what scale does it, does the magic happen? If that's one way to think about it. And so oftentimes I think a mistake that founders make is they assume that at scale they're going to get magical network effects, and then they spend a ton of money on user acquisition. And then they finally get all those users onboarded, but their, the network effects are not that big and users, you know, generally can leave, right?

So and then if they're not staying on your, on your network all the time then the network effects fail to materialize. Clubhouse is a great example. I think that's an interesting investment, right? No, yeah. Yeah. Please, yeah. So in many ways... So Clubhouse, for those who don't remember spending too much time on Twitter during COVID was a kind of a voice, group voice chat network- Yeah

Where people had kind of channels. They could start their own channels, and then a bunch of people would be talking about a particular topic. There'd be topic themes and so on. And during COVID, it, there was a burst where a lot of people were using it, and then it kind of slowly faded away. Yeah. And that's...

And just thinking through that, you would think that this is, has some of the features of like a WhatsApp or something. It's a kind of like a communication app, and so we know that those have network effects.

But-
