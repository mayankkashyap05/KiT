# 🗂️ Codebase

<!-- AUTO-GENERATED — do not edit by hand -->

| Field | Value |
| ----- | ----- |
| **Generated** | `2026-11-30 01:03:51` |
| **Source mode** | Auto-discover |
| **Base directory** | `C:\Users\kashy\OneDrive\Documents\KiT` |
| **Total files** | 44 |

## 📑 Table of Contents

1. [Project Structure](#-project-structure)
2. [File Contents](#-file-contents)
   - [LICENSE](#license)
   - [README.md](#readmemd)
   - [requirements.txt](#requirementstxt)
   - [ckpt/README.md](#ckptreadmemd)
   - [configs/dit_100m.yaml](#configsdit-100myaml)
   - [configs/dit_300m.yaml](#configsdit-300myaml)
   - [configs/dit_30m.yaml](#configsdit-30myaml)
   - [data/README.md](#datareadmemd)
   - [docs/EVALUATION.md](#docsevaluationmd)
   - [eval/backtest.py](#evalbacktestpy)
   - [eval/cal_metrics.py](#evalcal-metricspy)
   - [eval/infer_for_eval.py](#evalinfer-for-evalpy)
   - [eval/infer_for_pred.py](#evalinfer-for-predpy)
   - [kit_v1/__init__.py](#kit-v1--init--py)
   - [kit_v1/config.py](#kit-v1configpy)
   - [kit_v1/data/__init__.py](#kit-v1data--init--py)
   - [kit_v1/data/calendar.py](#kit-v1datacalendarpy)
   - [kit_v1/data/features.py](#kit-v1datafeaturespy)
   - [kit_v1/data/normalize.py](#kit-v1datanormalizepy)
   - [kit_v1/infer/__init__.py](#kit-v1infer--init--py)
   - [kit_v1/infer/loader.py](#kit-v1inferloaderpy)
   - [kit_v1/infer/postprocess.py](#kit-v1inferpostprocesspy)
   - [kit_v1/infer/sampler.py](#kit-v1infersamplerpy)
   - [kit_v1/infer/window.py](#kit-v1inferwindowpy)
   - [kit_v1/model/__init__.py](#kit-v1model--init--py)
   - [kit_v1/model/adaln.py](#kit-v1modeladalnpy)
   - [kit_v1/model/attention.py](#kit-v1modelattentionpy)
   - [kit_v1/model/block.py](#kit-v1modelblockpy)
   - [kit_v1/model/dit.py](#kit-v1modelditpy)
   - [kit_v1/model/embeddings.py](#kit-v1modelembeddingspy)
   - [kit_v1/model/norms.py](#kit-v1modelnormspy)
   - [kit_v1/model/rope.py](#kit-v1modelropepy)
   - [kit_v1/model/swiglu.py](#kit-v1modelswiglupy)
   - [kit_v1/train/README.md](#kit-v1trainreadmemd)
   - [results/backtest_results/summary_top10.csv](#resultsbacktest-resultssummary-top10csv)
   - [results/infer_for_eval/README.md](#resultsinfer-for-evalreadmemd)
   - [results/infer_for_pred/300260.SZ_30m_20260126.npz](#resultsinfer-for-pred300260sz-30m-20260126npz)
   - [results/infer_for_pred/300368.SZ_1d_20260105.npz](#resultsinfer-for-pred300368sz-1d-20260105npz)
   - [results/infer_for_pred/300591.SZ_5m_20260123.npz](#resultsinfer-for-pred300591sz-5m-20260123npz)
   - [results/infer_for_pred/300733.SZ_1h_20260209.npz](#resultsinfer-for-pred300733sz-1h-20260209npz)
   - [results/infer_for_pred/600681.SH_1m_20260204.npz](#resultsinfer-for-pred600681sh-1m-20260204npz)
   - [results/infer_for_pred/600989.SH_15m_20260206.npz](#resultsinfer-for-pred600989sh-15m-20260206npz)
   - [results/infer_for_pred/603590.SH_2h_20260119.npz](#resultsinfer-for-pred603590sh-2h-20260119npz)
   - [scripts/README.md](#scriptsreadmemd)

## 📁 Project Structure

```
.
├── LICENSE
├── README.md
├── requirements.txt
├── ckpt
│   └── README.md
├── configs
│   ├── dit_100m.yaml
│   ├── dit_300m.yaml
│   └── dit_30m.yaml
├── data
│   └── README.md
├── docs
│   └── EVALUATION.md
├── eval
│   ├── backtest.py
│   ├── cal_metrics.py
│   ├── infer_for_eval.py
│   └── infer_for_pred.py
├── kit_v1
│   ├── __init__.py
│   ├── config.py
│   ├── data
│   │   ├── __init__.py
│   │   ├── calendar.py
│   │   ├── features.py
│   │   └── normalize.py
│   ├── infer
│   │   ├── __init__.py
│   │   ├── loader.py
│   │   ├── postprocess.py
│   │   ├── sampler.py
│   │   └── window.py
│   ├── model
│   │   ├── __init__.py
│   │   ├── adaln.py
│   │   ├── attention.py
│   │   ├── block.py
│   │   ├── dit.py
│   │   ├── embeddings.py
│   │   ├── norms.py
│   │   ├── rope.py
│   │   └── swiglu.py
│   └── train
│       └── README.md
├── results
│   ├── backtest_results
│   │   └── summary_top10.csv
│   ├── infer_for_eval
│   │   └── README.md
│   └── infer_for_pred
│       ├── 300260.SZ_30m_20260126.npz
│       ├── 300368.SZ_1d_20260105.npz
│       ├── 300591.SZ_5m_20260123.npz
│       ├── 300733.SZ_1h_20260209.npz
│       ├── 600681.SH_1m_20260204.npz
│       ├── 600989.SH_15m_20260206.npz
│       └── 603590.SH_2h_20260119.npz
└── scripts
    └── README.md
```

## 📄 File Contents

### `LICENSE`

```text
                    GNU AFFERO GENERAL PUBLIC LICENSE
                       Version 3, 19 November 2007

 Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>
 Everyone is permitted to copy and distribute verbatim copies
 of this license document, but changing it is not allowed.

                            Preamble

  The GNU Affero General Public License is a free, copyleft license for
software and other kinds of works, specifically designed to ensure
cooperation with the community in the case of network server software.

  The licenses for most software and other practical works are designed
to take away your freedom to share and change the works.  By contrast,
our General Public Licenses are intended to guarantee your freedom to
share and change all versions of a program--to make sure it remains free
software for all its users.

  When we speak of free software, we are referring to freedom, not
price.  Our General Public Licenses are designed to make sure that you
have the freedom to distribute copies of free software (and charge for
them if you wish), that you receive source code or can get it if you
want it, that you can change the software or use pieces of it in new
free programs, and that you know you can do these things.

  Developers that use our General Public Licenses protect your rights
with two steps: (1) assert copyright on the software, and (2) offer
you this License which gives you legal permission to copy, distribute
and/or modify the software.

  A secondary benefit of defending all users' freedom is that
improvements made in alternate versions of the program, if they
receive widespread use, become available for other developers to
incorporate.  Many developers of free software are heartened and
encouraged by the resulting cooperation.  However, in the case of
software used on network servers, this result may fail to come about.
The GNU General Public License permits making a modified version and
letting the public access it on a server without ever releasing its
source code to the public.

  The GNU Affero General Public License is designed specifically to
ensure that, in such cases, the modified source code becomes available
to the community.  It requires the operator of a network server to
provide the source code of the modified version running there to the
users of that server.  Therefore, public use of a modified version, on
a publicly accessible server, gives the public access to the source
code of the modified version.

  An older license, called the Affero General Public License and
published by Affero, was designed to accomplish similar goals.  This is
a different license, not a version of the Affero GPL, but Affero has
released a new version of the Affero GPL which permits relicensing under
this license.

  The precise terms and conditions for copying, distribution and
modification follow.

                       TERMS AND CONDITIONS

  0. Definitions.

  "This License" refers to version 3 of the GNU Affero General Public License.

  "Copyright" also means copyright-like laws that apply to other kinds of
works, such as semiconductor masks.

  "The Program" refers to any copyrightable work licensed under this
License.  Each licensee is addressed as "you".  "Licensees" and
"recipients" may be individuals or organizations.

  To "modify" a work means to copy from or adapt all or part of the work
in a fashion requiring copyright permission, other than the making of an
exact copy.  The resulting work is called a "modified version" of the
earlier work or a work "based on" the earlier work.

  A "covered work" means either the unmodified Program or a work based
on the Program.

  To "propagate" a work means to do anything with it that, without
permission, would make you directly or secondarily liable for
infringement under applicable copyright law, except executing it on a
computer or modifying a private copy.  Propagation includes copying,
distribution (with or without modification), making available to the
public, and in some countries other activities as well.

  To "convey" a work means any kind of propagation that enables other
parties to make or receive copies.  Mere interaction with a user through
a computer network, with no transfer of a copy, is not conveying.

  An interactive user interface displays "Appropriate Legal Notices"
to the extent that it includes a convenient and prominently visible
feature that (1) displays an appropriate copyright notice, and (2)
tells the user that there is no warranty for the work (except to the
extent that warranties are provided), that licensees may convey the
work under this License, and how to view a copy of this License.  If
the interface presents a list of user commands or options, such as a
menu, a prominent item in the list meets this criterion.

  1. Source Code.

  The "source code" for a work means the preferred form of the work
for making modifications to it.  "Object code" means any non-source
form of a work.

  A "Standard Interface" means an interface that either is an official
standard defined by a recognized standards body, or, in the case of
interfaces specified for a particular programming language, one that
is widely used among developers working in that language.

  The "System Libraries" of an executable work include anything, other
than the work as a whole, that (a) is included in the normal form of
packaging a Major Component, but which is not part of that Major
Component, and (b) serves only to enable use of the work with that
Major Component, or to implement a Standard Interface for which an
implementation is available to the public in source code form.  A
"Major Component", in this context, means a major essential component
(kernel, window system, and so on) of the specific operating system
(if any) on which the executable work runs, or a compiler used to
produce the work, or an object code interpreter used to run it.

  The "Corresponding Source" for a work in object code form means all
the source code needed to generate, install, and (for an executable
work) run the object code and to modify the work, including scripts to
control those activities.  However, it does not include the work's
System Libraries, or general-purpose tools or generally available free
programs which are used unmodified in performing those activities but
which are not part of the work.  For example, Corresponding Source
includes interface definition files associated with source files for
the work, and the source code for shared libraries and dynamically
linked subprograms that the work is specifically designed to require,
such as by intimate data communication or control flow between those
subprograms and other parts of the work.

  The Corresponding Source need not include anything that users
can regenerate automatically from other parts of the Corresponding
Source.

  The Corresponding Source for a work in source code form is that
same work.

  2. Basic Permissions.

  All rights granted under this License are granted for the term of
copyright on the Program, and are irrevocable provided the stated
conditions are met.  This License explicitly affirms your unlimited
permission to run the unmodified Program.  The output from running a
covered work is covered by this License only if the output, given its
content, constitutes a covered work.  This License acknowledges your
rights of fair use or other equivalent, as provided by copyright law.

  You may make, run and propagate covered works that you do not
convey, without conditions so long as your license otherwise remains
in force.  You may convey covered works to others for the sole purpose
of having them make modifications exclusively for you, or provide you
with facilities for running those works, provided that you comply with
the terms of this License in conveying all material for which you do
not control copyright.  Those thus making or running the covered works
for you must do so exclusively on your behalf, under your direction
and control, on terms that prohibit them from making any copies of
your copyrighted material outside their relationship with you.

  Conveying under any other circumstances is permitted solely under
the conditions stated below.  Sublicensing is not allowed; section 10
makes it unnecessary.

  3. Protecting Users' Legal Rights From Anti-Circumvention Law.

  No covered work shall be deemed part of an effective technological
measure under any applicable law fulfilling obligations under article
11 of the WIPO copyright treaty adopted on 20 December 1996, or
similar laws prohibiting or restricting circumvention of such
measures.

  When you convey a covered work, you waive any legal power to forbid
circumvention of technological measures to the extent such circumvention
is effected by exercising rights under this License with respect to
the covered work, and you disclaim any intention to limit operation or
modification of the work as a means of enforcing, against the work's
users, your or third parties' legal rights to forbid circumvention of
technological measures.

  4. Conveying Verbatim Copies.

  You may convey verbatim copies of the Program's source code as you
receive it, in any medium, provided that you conspicuously and
appropriately publish on each copy an appropriate copyright notice;
keep intact all notices stating that this License and any
non-permissive terms added in accord with section 7 apply to the code;
keep intact all notices of the absence of any warranty; and give all
recipients a copy of this License along with the Program.

  You may charge any price or no price for each copy that you convey,
and you may offer support or warranty protection for a fee.

  5. Conveying Modified Source Versions.

  You may convey a work based on the Program, or the modifications to
produce it from the Program, in the form of source code under the
terms of section 4, provided that you also meet all of these conditions:

    a) The work must carry prominent notices stating that you modified
    it, and giving a relevant date.

    b) The work must carry prominent notices stating that it is
    released under this License and any conditions added under section
    7.  This requirement modifies the requirement in section 4 to
    "keep intact all notices".

    c) You must license the entire work, as a whole, under this
    License to anyone who comes into possession of a copy.  This
    License will therefore apply, along with any applicable section 7
    additional terms, to the whole of the work, and all its parts,
    regardless of how they are packaged.  This License gives no
    permission to license the work in any other way, but it does not
    invalidate such permission if you have separately received it.

    d) If the work has interactive user interfaces, each must display
    Appropriate Legal Notices; however, if the Program has interactive
    interfaces that do not display Appropriate Legal Notices, your
    work need not make them do so.

  A compilation of a covered work with other separate and independent
works, which are not by their nature extensions of the covered work,
and which are not combined with it such as to form a larger program,
in or on a volume of a storage or distribution medium, is called an
"aggregate" if the compilation and its resulting copyright are not
used to limit the access or legal rights of the compilation's users
beyond what the individual works permit.  Inclusion of a covered work
in an aggregate does not cause this License to apply to the other
parts of the aggregate.

  6. Conveying Non-Source Forms.

  You may convey a covered work in object code form under the terms
of sections 4 and 5, provided that you also convey the
machine-readable Corresponding Source under the terms of this License,
in one of these ways:

    a) Convey the object code in, or embodied in, a physical product
    (including a physical distribution medium), accompanied by the
    Corresponding Source fixed on a durable physical medium
    customarily used for software interchange.

    b) Convey the object code in, or embodied in, a physical product
    (including a physical distribution medium), accompanied by a
    written offer, valid for at least three years and valid for as
    long as you offer spare parts or customer support for that product
    model, to give anyone who possesses the object code either (1) a
    copy of the Corresponding Source for all the software in the
    product that is covered by this License, on a durable physical
    medium customarily used for software interchange, for a price no
    more than your reasonable cost of physically performing this
    conveying of source, or (2) access to copy the
    Corresponding Source from a network server at no charge.

    c) Convey individual copies of the object code with a copy of the
    written offer to provide the Corresponding Source.  This
    alternative is allowed only occasionally and noncommercially, and
    only if you received the object code with such an offer, in accord
    with subsection 6b.

    d) Convey the object code by offering access from a designated
    place (gratis or for a charge), and offer equivalent access to the
    Corresponding Source in the same way through the same place at no
    further charge.  You need not require recipients to copy the
    Corresponding Source along with the object code.  If the place to
    copy the object code is a network server, the Corresponding Source
    may be on a different server (operated by you or a third party)
    that supports equivalent copying facilities, provided you maintain
    clear directions next to the object code saying where to find the
    Corresponding Source.  Regardless of what server hosts the
    Corresponding Source, you remain obligated to ensure that it is
    available for as long as needed to satisfy these requirements.

    e) Convey the object code using peer-to-peer transmission, provided
    you inform other peers where the object code and Corresponding
    Source of the work are being offered to the general public at no
    charge under subsection 6d.

  A separable portion of the object code, whose source code is excluded
from the Corresponding Source as a System Library, need not be
included in conveying the object code work.

  A "User Product" is either (1) a "consumer product", which means any
tangible personal property which is normally used for personal, family,
or household purposes, or (2) anything designed or sold for incorporation
into a dwelling.  In determining whether a product is a consumer product,
doubtful cases shall be resolved in favor of coverage.  For a particular
product received by a particular user, "normally used" refers to a
typical or common use of that class of product, regardless of the status
of the particular user or of the way in which the particular user
actually uses, or expects or is expected to use, the product.  A product
is a consumer product regardless of whether the product has substantial
commercial, industrial or non-consumer uses, unless such uses represent
the only significant mode of use of the product.

  "Installation Information" for a User Product means any methods,
procedures, authorization keys, or other information required to install
and execute modified versions of a covered work in that User Product from
a modified version of its Corresponding Source.  The information must
suffice to ensure that the continued functioning of the modified object
code is in no case prevented or interfered with solely because
modification has been made.

  If you convey an object code work under this section in, or with, or
specifically for use in, a User Product, and the conveying occurs as
part of a transaction in which the right of possession and use of the
User Product is transferred to the recipient in perpetuity or for a
fixed term (regardless of how the transaction is characterized), the
Corresponding Source conveyed under this section must be accompanied
by the Installation Information.  But this requirement does not apply
if neither you nor any third party retains the ability to install
modified object code on the User Product (for example, the work has
been installed in ROM).

  The requirement to provide Installation Information does not include a
requirement to continue to provide support service, warranty, or updates
for a work that has been modified or installed by the recipient, or for
the User Product in which it has been modified or installed.  Access to a
network may be denied when the modification itself materially and
adversely affects the operation of the network or violates the rules and
protocols for communication across the network.

  Corresponding Source conveyed, and Installation Information provided,
in accord with this section must be in a format that is publicly
documented (and with an implementation available to the public in
source code form), and must require no special password or key for
unpacking, reading or copying.

  7. Additional Terms.

  "Additional permissions" are terms that supplement the terms of this
License by making exceptions from one or more of its conditions.
Additional permissions that are applicable to the entire Program shall
be treated as though they were included in this License, to the extent
that they are valid under applicable law.  If additional permissions
apply only to part of the Program, that part may be used separately
under those permissions, but the entire Program remains governed by
this License without regard to the additional permissions.

  When you convey a copy of a covered work, you may at your option
remove any additional permissions from that copy, or from any part of
it.  (Additional permissions may be written to require their own
removal in certain cases when you modify the work.)  You may place
additional permissions on material, added by you to a covered work,
for which you have or can give appropriate copyright permission.

  Notwithstanding any other provision of this License, for material you
add to a covered work, you may (if authorized by the copyright holders of
that material) supplement the terms of this License with terms:

    a) Disclaiming warranty or limiting liability differently from the
    terms of sections 15 and 16 of this License; or

    b) Requiring preservation of specified reasonable legal notices or
    author attributions in that material or in the Appropriate Legal
    Notices displayed by works containing it; or

    c) Prohibiting misrepresentation of the origin of that material, or
    requiring that modified versions of such material be marked in
    reasonable ways as different from the original version; or

    d) Limiting the use for publicity purposes of names of licensors or
    authors of the material; or

    e) Declining to grant rights under trademark law for use of some
    trade names, trademarks, or service marks; or

    f) Requiring indemnification of licensors and authors of that
    material by anyone who conveys the material (or modified versions of
    it) with contractual assumptions of liability to the recipient, for
    any liability that these contractual assumptions directly impose on
    those licensors and authors.

  All other non-permissive additional terms are considered "further
restrictions" within the meaning of section 10.  If the Program as you
received it, or any part of it, contains a notice stating that it is
governed by this License along with a term that is a further
restriction, you may remove that term.  If a license document contains
a further restriction but permits relicensing or conveying under this
License, you may add to a covered work material governed by the terms
of that license document, provided that the further restriction does
not survive such relicensing or conveying.

  If you add terms to a covered work in accord with this section, you
must place, in the relevant source files, a statement of the
additional terms that apply to those files, or a notice indicating
where to find the applicable terms.

  Additional terms, permissive or non-permissive, may be stated in the
form of a separately written license, or stated as exceptions;
the above requirements apply either way.

  8. Termination.

  You may not propagate or modify a covered work except as expressly
provided under this License.  Any attempt otherwise to propagate or
modify it is void, and will automatically terminate your rights under
this License (including any patent licenses granted under the third
paragraph of section 11).

  However, if you cease all violation of this License, then your
license from a particular copyright holder is reinstated (a)
provisionally, unless and until the copyright holder explicitly and
finally terminates your license, and (b) permanently, if the copyright
holder fails to notify you of the violation by some reasonable means
prior to 60 days after the cessation.

  Moreover, your license from a particular copyright holder is
reinstated permanently if the copyright holder notifies you of the
violation by some reasonable means, this is the first time you have
received notice of violation of this License (for any work) from that
copyright holder, and you cure the violation prior to 30 days after
your receipt of the notice.

  Termination of your rights under this section does not terminate the
licenses of parties who have received copies or rights from you under
this License.  If your rights have been terminated and not permanently
reinstated, you do not qualify to receive new licenses for the same
material under section 10.

  9. Acceptance Not Required for Having Copies.

  You are not required to accept this License in order to receive or
run a copy of the Program.  Ancillary propagation of a covered work
occurring solely as a consequence of using peer-to-peer transmission
to receive a copy likewise does not require acceptance.  However,
nothing other than this License grants you permission to propagate or
modify any covered work.  These actions infringe copyright if you do
not accept this License.  Therefore, by modifying or propagating a
covered work, you indicate your acceptance of this License to do so.

  10. Automatic Licensing of Downstream Recipients.

  Each time you convey a covered work, the recipient automatically
receives a license from the original licensors, to run, modify and
propagate that work, subject to this License.  You are not responsible
for enforcing compliance by third parties with this License.

  An "entity transaction" is a transaction transferring control of an
organization, or substantially all assets of one, or subdividing an
organization, or merging organizations.  If propagation of a covered
work results from an entity transaction, each party to that
transaction who receives a copy of the work also receives whatever
licenses to the work the party's predecessor in interest had or could
give under the previous paragraph, plus a right to possession of the
Corresponding Source of the work from the predecessor in interest, if
the predecessor has it or can get it with reasonable efforts.

  You may not impose any further restrictions on the exercise of the
rights granted or affirmed under this License.  For example, you may
not impose a license fee, royalty, or other charge for exercise of
rights granted under this License, and you may not initiate litigation
(including a cross-claim or counterclaim in a lawsuit) alleging that
any patent claim is infringed by making, using, selling, offering for
sale, or importing the Program or any portion of it.

  11. Patents.

  A "contributor" is a copyright holder who authorizes use under this
License of the Program or a work on which the Program is based.  The
work thus licensed is called the contributor's "contributor version".

  A contributor's "essential patent claims" are all patent claims
owned or controlled by the contributor, whether already acquired or
hereafter acquired, that would be infringed by some manner, permitted
by this License, of making, using, or selling its contributor version,
but do not include claims that would be infringed only as a
consequence of further modification of the contributor version.  For
purposes of this definition, "control" includes the right to grant
patent sublicenses in a manner consistent with the requirements of
this License.

  Each contributor grants you a non-exclusive, worldwide, royalty-free
patent license under the contributor's essential patent claims, to
make, use, sell, offer for sale, import and otherwise run, modify and
propagate the contents of its contributor version.

  In the following three paragraphs, a "patent license" is any express
agreement or commitment, however denominated, not to enforce a patent
(such as an express permission to practice a patent or covenant not to
sue for patent infringement).  To "grant" such a patent license to a
party means to make such an agreement or commitment not to enforce a
patent against the party.

  If you convey a covered work, knowingly relying on a patent license,
and the Corresponding Source of the work is not available for anyone
to copy, free of charge and under the terms of this License, through a
publicly available network server or other readily accessible means,
then you must either (1) cause the Corresponding Source to be so
available, or (2) arrange to deprive yourself of the benefit of the
patent license for this particular work, or (3) arrange, in a manner
consistent with the requirements of this License, to extend the patent
license to downstream recipients.  "Knowingly relying" means you have
actual knowledge that, but for the patent license, your conveying the
covered work in a country, or your recipient's use of the covered work
in a country, would infringe one or more identifiable patents in that
country that you have reason to believe are valid.

  If, pursuant to or in connection with a single transaction or
arrangement, you convey, or propagate by procuring conveyance of, a
covered work, and grant a patent license to some of the parties
receiving the covered work authorizing them to use, propagate, modify
or convey a specific copy of the covered work, then the patent license
you grant is automatically extended to all recipients of the covered
work and works based on it.

  A patent license is "discriminatory" if it does not include within
the scope of its coverage, prohibits the exercise of, or is
conditioned on the non-exercise of one or more of the rights that are
specifically granted under this License.  You may not convey a covered
work if you are a party to an arrangement with a third party that is
in the business of distributing software, under which you make payment
to the third party based on the extent of your activity of conveying
the work, and under which the third party grants, to any of the
parties who would receive the covered work from you, a discriminatory
patent license (a) in connection with copies of the covered work
conveyed by you (or copies made from those copies), or (b) primarily
for and in connection with specific products or compilations that
contain the covered work, unless you entered into that arrangement,
or that patent license was granted, prior to 28 March 2007.

  Nothing in this License shall be construed as excluding or limiting
any implied license or other defenses to infringement that may
otherwise be available to you under applicable patent law.

  12. No Surrender of Others' Freedom.

  If conditions are imposed on you (whether by court order, agreement or
otherwise) that contradict the conditions of this License, they do not
excuse you from the conditions of this License.  If you cannot convey a
covered work so as to satisfy simultaneously your obligations under this
License and any other pertinent obligations, then as a consequence you may
not convey it at all.  For example, if you agree to terms that obligate you
to collect a royalty for further conveying from those to whom you convey
the Program, the only way you could satisfy both those terms and this
License would be to refrain entirely from conveying the Program.

  13. Remote Network Interaction; Use with the GNU General Public License.

  Notwithstanding any other provision of this License, if you modify the
Program, your modified version must prominently offer all users
interacting with it remotely through a computer network (if your version
supports such interaction) an opportunity to receive the Corresponding
Source of your version by providing access to the Corresponding Source
from a network server at no charge, through some standard or customary
means of facilitating copying of software.  This Corresponding Source
shall include the Corresponding Source for any work covered by version 3
of the GNU General Public License that is incorporated pursuant to the
following paragraph.

  Notwithstanding any other provision of this License, you have
permission to link or combine any covered work with a work licensed
under version 3 of the GNU General Public License into a single
combined work, and to convey the resulting work.  The terms of this
License will continue to apply to the part which is the covered work,
but the work with which it is combined will remain governed by version
3 of the GNU General Public License.

  14. Revised Versions of this License.

  The Free Software Foundation may publish revised and/or new versions of
the GNU Affero General Public License from time to time.  Such new versions
will be similar in spirit to the present version, but may differ in detail to
address new problems or concerns.

  Each version is given a distinguishing version number.  If the
Program specifies that a certain numbered version of the GNU Affero General
Public License "or any later version" applies to it, you have the
option of following the terms and conditions either of that numbered
version or of any later version published by the Free Software
Foundation.  If the Program does not specify a version number of the
GNU Affero General Public License, you may choose any version ever published
by the Free Software Foundation.

  If the Program specifies that a proxy can decide which future
versions of the GNU Affero General Public License can be used, that proxy's
public statement of acceptance of a version permanently authorizes you
to choose that version for the Program.

  Later license versions may give you additional or different
permissions.  However, no additional obligations are imposed on any
author or copyright holder as a result of your choosing to follow a
later version.

  15. Disclaimer of Warranty.

  THERE IS NO WARRANTY FOR THE PROGRAM, TO THE EXTENT PERMITTED BY
APPLICABLE LAW.  EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT
HOLDERS AND/OR OTHER PARTIES PROVIDE THE PROGRAM "AS IS" WITHOUT WARRANTY
OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO,
THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR
PURPOSE.  THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE PROGRAM
IS WITH YOU.  SHOULD THE PROGRAM PROVE DEFECTIVE, YOU ASSUME THE COST OF
ALL NECESSARY SERVICING, REPAIR OR CORRECTION.

  16. Limitation of Liability.

  IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING
WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MODIFIES AND/OR CONVEYS
THE PROGRAM AS PERMITTED ABOVE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY
GENERAL, SPECIAL, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE
USE OR INABILITY TO USE THE PROGRAM (INCLUDING BUT NOT LIMITED TO LOSS OF
DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD
PARTIES OR A FAILURE OF THE PROGRAM TO OPERATE WITH ANY OTHER PROGRAMS),
EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF
SUCH DAMAGES.

  17. Interpretation of Sections 15 and 16.

  If the disclaimer of warranty and limitation of liability provided
above cannot be given local legal effect according to their terms,
reviewing courts shall apply local law that most closely approximates
an absolute waiver of all civil liability in connection with the
Program, unless a warranty or assumption of liability accompanies a
copy of the Program in return for a fee.

                     END OF TERMS AND CONDITIONS

            How to Apply These Terms to Your New Programs

  If you develop a new program, and you want it to be of the greatest
possible use to the public, the best way to achieve this is to make it
free software which everyone can redistribute and change under these terms.

  To do so, attach the following notices to the program.  It is safest
to attach them to the start of each source file to most effectively
state the exclusion of warranty; and each file should have at least
the "copyright" line and a pointer to where the full notice is found.

    <one line to give the program's name and a brief idea of what it does.>
    Copyright (C) <year>  <name of author>

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU Affero General Public License as published
    by the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU Affero General Public License for more details.

    You should have received a copy of the GNU Affero General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.

Also add information on how to contact you by electronic and paper mail.

  If your software can interact with users remotely through a computer
network, you should also make sure that it provides a way for users to
get its source.  For example, if your program is a web application, its
interface could display a "Source" link that leads users to an archive
of the code.  There are many ways you could offer source, and different
solutions will be better for different programs; see section 13 for the
specific requirements.

  You should also get your employer (if you work as a programmer) or school,
if any, to sign a "copyright disclaimer" for the program, if necessary.
For more information on this, and how to apply and follow the GNU AGPL, see
<https://www.gnu.org/licenses/>.

```

---

### `README.md`

```markdown

<h1 align="center">KiT: A Foundation Model for Candlestick Time-Series Forecasting via Diffusion Transformers</h1>


<div align="center">
  
[![arXiv](https://img.shields.io/badge/arXiv-2609.34507-b31b1b.svg)](https://arxiv.org/abs/2609.34507)
<a href="./LICENSE">
  <img src="https://img.shields.io/badge/License-AGPL_v3-green.svg" alt="License: AGPL-3.0">
</a>
<a href="./assets/group_qr.jpg"><img src="https://img.shields.io/badge/WeChat-KiT Group-07C160?logo=wechat&logoColor=white" alt="WeChat"></a>
<a href="https://trading.etfnav.org/?lang=en"><img src="https://img.shields.io/badge/Live_Prediction-Demo-2563EB" alt="Live Prediction"></a>
</div>


> KiT is a diffusion-based foundation model for candlestick (K-line) forecasting. It is trained on billions of bars spanning U.S. equities, Chinese A-shares, and cryptocurrencies across seven granularities, from one minute to one day, and achieves SOTA performance in both return forecasting and volatility prediction.

## 💰 Live Prediction

We provide live candlestick forecasts from KiT on some stocks. 👉 [View live predictions](https://trading.etfnav.org/?lang=en)

> ⚠️ For research purposes only. Not financial advice.

## 📑 Todo List
- Train
    - [ ] training infra
    - [ ] training code
- Eval 
    - [x] specific stock forecasting
    - [x] inference over the validation set
    - [x] simple backtest strategy
- Data
    - [x] 100 stocks demo data 
    - [ ] data preparation scripts
- Model
    - [x] KiT-L: step_market_284M.pt
    - [x] KiT-L: step_market_284M_train260410.pt
- Demo
    - [x] Live Prediction 

## 📖 Intro

![KiT architecture, sequence encoding, and KiT block](assets/main.png)

KiT casts multi-horizon candlestick forecasting as conditional path generation via flow matching. The overall pipeline is illustrated above: raw OHLCV bars are encoded into a five-dimensional log-ratio state $x_t=(r_{\mathrm{gap}}, r_{\mathrm{body}}, r_{\mathrm{up}}, r_{\mathrm{dn}}, v_t)$, which is the state the diffusion model operates on. History and horizon are assembled into a single token sequence and processed by the KiT backbone, the history is returned bit-identical and only the forecast span is filled in with generated bars. In KiT block, signals that are constant over the window modulate every layer through a shared AdaLN trunk, whereas signals that vary per bar are added directly to the token embeddings.

## 📈 Paper Results

### Backtest

<div align="center">
<img src="assets/backtest_two_scales.png" width="70%">
</div>

### Return & volatility forecasting

<div align="center">
  
<table width="100%">
<thead>
<tr>
<th align="left">Method</th>
<th align="right">1m ↑</th>
<th align="right">5m ↑</th>
<th align="right">15m ↑</th>
<th align="right">30m ↑</th>
<th align="right">1h ↑</th>
<th align="right">2h ↑</th>
<th align="right">1d ↑</th>
<th align="right">Mean ↑</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>KiT</strong></td>
<td align="right"><strong>.0215</strong></td>
<td align="right"><strong>.0576</strong></td>
<td align="right"><strong>.0526</strong></td>
<td align="right"><strong>.0474</strong></td>
<td align="right"><strong>.0383</strong></td>
<td align="right"><strong>.0651</strong></td>
<td align="right"><strong>.1168</strong></td>
<td align="right"><strong>.0571</strong></td>
</tr>
<tr>
<td>Kronos-base</td>
<td align="right">.0158</td>
<td align="right">.0426</td>
<td align="right">.0442</td>
<td align="right">.0064</td>
<td align="right">.0128</td>
<td align="right">.0514</td>
<td align="right">.1046</td>
<td align="right">.0342</td>
</tr>
<tr>
<td>Kronos-base-FT</td>
<td align="right">.0192</td>
<td align="right">.0536</td>
<td align="right">.0484</td>
<td align="right">.0408</td>
<td align="right">.0304</td>
<td align="right">.0622</td>
<td align="right">.1101</td>
<td align="right">.0521</td>
</tr>
<tr>
<td>Sundial</td>
<td align="right">.0148</td>
<td align="right">.0386</td>
<td align="right">.0434</td>
<td align="right">.0082</td>
<td align="right">.0046</td>
<td align="right">.0214</td>
<td align="right">.0837</td>
<td align="right">.0209</td>
</tr>
<tr>
<td>Chronos-Bolt extended</td>
<td align="right">.0362</td>
<td align="right">.0088</td>
<td align="right">.0186</td>
<td align="right">.0964</td>
<td align="right">.0068</td>
<td align="right">.2159</td>
<td align="right">.0052</td>
<td align="right">.0461</td>
</tr>
<tr>
<td>Chronos-2</td>
<td align="right">.0168</td>
<td align="right">.0286</td>
<td align="right">.0362</td>
<td align="right">.0184</td>
<td align="right">.0162</td>
<td align="right">.0648</td>
<td align="right">.0556</td>
<td align="right">.0054</td>
</tr>
<tr>
<td>TimesFM 2.5</td>
<td align="right">.0126</td>
<td align="right">.0284</td>
<td align="right">.0160</td>
<td align="right">.0797</td>
<td align="right">.0089</td>
<td align="right">.0747</td>
<td align="right">.0116</td>
<td align="right">.0181</td>
</tr>
<tr>
<td>TimesFM 3</td>
<td align="right">.0046</td>
<td align="right">.0338</td>
<td align="right">.0374</td>
<td align="right">.0168</td>
<td align="right">.0294</td>
<td align="right">.0586</td>
<td align="right">.0479</td>
<td align="right">.0111</td>
</tr>
<tr>
<td>Historical return bootstrap</td>
<td align="right">.0296</td>
<td align="right">.0128</td>
<td align="right">.0346</td>
<td align="right">.0267</td>
<td align="right">.0341</td>
<td align="right">.0020</td>
<td align="right">.0982</td>
<td align="right">.0120</td>
</tr>
<tr>
<td>TimeGrad adapted</td>
<td align="right">.0136</td>
<td align="right">.0088</td>
<td align="right">.0362</td>
<td align="right">.0046</td>
<td align="right">.0248</td>
<td align="right">.0574</td>
<td align="right">.0792</td>
<td align="right">.0250</td>
</tr>
<tr>
<td>Diffusion-TS adapted</td>
<td align="right">.0090</td>
<td align="right">.0284</td>
<td align="right">.0206</td>
<td align="right">.0292</td>
<td align="right">.0746</td>
<td align="right">.0198</td>
<td align="right">.1654</td>
<td align="right">.0190</td>
</tr>
<tr>
<td>TSFlow adapted</td>
<td align="right">.0174</td>
<td align="right">.0554</td>
<td align="right">.0466</td>
<td align="right">.0228</td>
<td align="right">.0102</td>
<td align="right">.0596</td>
<td align="right">.0673</td>
<td align="right">.0399</td>
</tr>
</tbody>
</table>

Table 1. RankIC of Return forecasting.

<br>


<table width="100%">
<thead>
<tr>
<th align="left">Method</th>
<th align="right">1m ↑</th>
<th align="right">5m ↑</th>
<th align="right">15m ↑</th>
<th align="right">30m ↑</th>
<th align="right">1h ↑</th>
<th align="right">2h ↑</th>
<th align="right">1d ↑</th>
<th align="right">Mean ↑</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>KiT</strong></td>
<td align="right"><strong>.7599</strong></td>
<td align="right"><strong>.6947</strong></td>
<td align="right"><strong>.6900</strong></td>
<td align="right"><strong>.5919</strong></td>
<td align="right"><strong>.5958</strong></td>
<td align="right"><strong>.6652</strong></td>
<td align="right"><strong>.6225</strong></td>
<td align="right"><strong>.6600</strong></td>
</tr>
<tr>
<td>Kronos-base</td>
<td align="right">.5900</td>
<td align="right">.4934</td>
<td align="right">.3955</td>
<td align="right">.3049</td>
<td align="right">.4699</td>
<td align="right">.5281</td>
<td align="right">.4498</td>
<td align="right">.4617</td>
</tr>
<tr>
<td>Kronos-base-FT</td>
<td align="right">.6193</td>
<td align="right">.5478</td>
<td align="right">.4466</td>
<td align="right">.3671</td>
<td align="right">.4974</td>
<td align="right">.5306</td>
<td align="right">.4727</td>
<td align="right">.4974</td>
</tr>
<tr>
<td>Sundial</td>
<td align="right">.6024</td>
<td align="right">.5477</td>
<td align="right">.5164</td>
<td align="right">.4591</td>
<td align="right">.5691</td>
<td align="right">.5534</td>
<td align="right">.4486</td>
<td align="right">.5281</td>
</tr>
<tr>
<td>Chronos-Bolt extended</td>
<td align="right">.5766</td>
<td align="right">.4821</td>
<td align="right">.4113</td>
<td align="right">.4289</td>
<td align="right">.3543</td>
<td align="right">.3797</td>
<td align="right">.3310</td>
<td align="right">.4234</td>
</tr>
<tr>
<td>Chronos-2</td>
<td align="right">.4427</td>
<td align="right">.3944</td>
<td align="right">.3671</td>
<td align="right">.4092</td>
<td align="right">.4264</td>
<td align="right">.4452</td>
<td align="right">.2260</td>
<td align="right">.3873</td>
</tr>
<tr>
<td>TimesFM 2.5</td>
<td align="right">.5184</td>
<td align="right">.4609</td>
<td align="right">.4435</td>
<td align="right">.4537</td>
<td align="right">.5407</td>
<td align="right">.4688</td>
<td align="right">.3096</td>
<td align="right">.4565</td>
</tr>
<tr>
<td>TimesFM 3</td>
<td align="right">.3870</td>
<td align="right">.4655</td>
<td align="right">.4117</td>
<td align="right">.3474</td>
<td align="right">.4470</td>
<td align="right">.3977</td>
<td align="right">.2507</td>
<td align="right">.3867</td>
</tr>
<tr>
<td>GARCH</td>
<td align="right">.3520</td>
<td align="right">.5940</td>
<td align="right">.6469</td>
<td align="right">.4850</td>
<td align="right">.5842</td>
<td align="right">.5681</td>
<td align="right">.4255</td>
<td align="right">.5222</td>
</tr>
<tr>
<td>TimeGrad adapted</td>
<td align="right">.0736</td>
<td align="right">.1967</td>
<td align="right">.0056</td>
<td align="right">.1586</td>
<td align="right">.5201</td>
<td align="right">.4418</td>
<td align="right">.1702</td>
<td align="right">.1785</td>
</tr>
<tr>
<td>Diffusion-TS adapted</td>
<td align="right">.4462</td>
<td align="right">.1787</td>
<td align="right">.1483</td>
<td align="right">.0246</td>
<td align="right">.4236</td>
<td align="right">.3488</td>
<td align="right">.4563</td>
<td align="right">.2895</td>
</tr>
<tr>
<td>TSFlow adapted</td>
<td align="right">.3244</td>
<td align="right">.3230</td>
<td align="right">.4043</td>
<td align="right">.5658</td>
<td align="right">.5290</td>
<td align="right">.3648</td>
<td align="right">.5250</td>
<td align="right">.4338</td>
</tr>
</tbody>
</table>

Table 2. RankIC of Volatility prediction

</div>


## 🚀 Get started

### 1. Setup

#### Requirements

- A CUDA GPU for inference (6GB+ VRAM recommended)
- Python >= 3.10
- PyTorch >= 2.4 (with CUDA support)

#### Installation

1. Clone the repository:

```bash
git clone https://github.com/Luciferbobo/KiT.git
cd KiT
```

2. Create and activate a conda environment:

```bash
conda create -n kit python=3.13 -y
conda activate kit
```

3. Install dependencies:

```bash
# Install PyTorch with CUDA support (adjust cuda version as needed)
pip install torch>=2.4 --index-url https://download.pytorch.org/whl/cu118

# Install other requirements
pip install -r requirements.txt
```

#### Download Model and Data

You can download the pre-trained model checkpoint and demo data from:

|  | Location | Hugging Face Link |
|---|---|---|
| Demo data  | `data/` | [KiT_data_demo](https://huggingface.co/datasets/Lucifer744/KiT_data_demo) |
| Model checkpoint | `ckpt/` | [KiT_model](https://huggingface.co/Lucifer744/KiT_model) |

Currently, there are two versions of the KiT available. See [KiT_model](https://huggingface.co/Lucifer744/KiT_model) for more details.

|Model| Training range | Ckpt Name |
|---|---|---|
| KiT-L | 2016-01-01 to 2025-12-31 | step_market_284M.pt |
| KiT-L | 2016-01-01 to 2026-04-10 | step_market_284M_train260410.pt |


**Quick download commands:**

```bash
# Install huggingface-cli if not already installed
pip install huggingface_hub

# Download the model checkpoint
huggingface-cli download Lucifer744/KiT_model --local-dir ckpt/

# Download the demo data
huggingface-cli download Lucifer744/KiT_data_demo --local-dir data/ --repo-type dataset
```

#### Using Your Own Data

The demo data includes 100 stocks. If you want to use your own data instead:

1. **Data format**: Each stock needs parquet files per timescale (1m, 5m, 15m, 30m, 1h, 2h, 1d) with columns:
   - `date`: timestamp (datetime64[ns])
   - `open`, `high`, `low`, `close`: prices (float64)
   - `volume`: trading volume (float64)

2. **Directory structure**:
   ```
   data/
   ├── instruments.json       # List of instruments with metadata
   ├── stats.json            # Normalization statistics
   ├── trade_dates.csv       # Trading calendar
   └── ashare/               # Or your market name
       ├── 000001.SZ_1m.parquet
       ├── 000001.SZ_5m.parquet
       └── ...
   ```

3. **instruments.json** should contain:
   ```json
   {
     "000001.SZ": {
       "name": "xxxx",
       "market": "SZ",
       "sector": "xxx",
       "list_date": "1991-04-03"
     }
   }
   ```

Refer to the demo data structure for the exact format requirements.

### 3. Train

TBD

### 4. Eval


#### (1) Forecast a specific stock and time

A case is `code,timescale,anchor`. The anchor is the end of the history window: the model reads the most recent `Lc` bars up to the anchor and predicts the next `Lh` bars.

```bash
python eval/infer_for_pred.py
python eval/infer_for_pred.py --case 601899.SH,5m,2026-03-04 --case 300750.SZ,30m,"2026-03-10 11:30"
```

Outputs go to `results/infer_for_pred/`. Plot legend: grey candles = tail of the history; red/green = real future; blue/purple = representative predicted path; blue bands = q05–q95 and q25–q75 of the K paths' close.

Window sizes are fixed by the model:

| Timescale | 1m | 5m | 15m | 30m | 1h | 2h | 1d |
|---|---|---|---|---|---|---|---|
| History `Lc` | 1200 | 960 | 800 | 640 | 400 | 360 | 250 |
| Horizon `Lh` | 120 | 96 | 64 | 40 | 20 | 20 | 20 |

We provide visualization for the prediction results. Your prediction results will be automatically plotted, and it should look like this:

<div align="center">
<img src="results/infer_for_pred/300591.SZ_5m_20260123.png" width="32%">
<img src="results/infer_for_pred/600989.SH_15m_20260206.png" width="32%">
<img src="results/infer_for_pred/300260.SZ_30m_20260126.png" width="32%">
<br>
<img src="results/infer_for_pred/300733.SZ_1h_20260209.png" width="32%">
<img src="results/infer_for_pred/603590.SH_2h_20260119.png" width="32%">
<img src="results/infer_for_pred/300368.SZ_1d_20260105.png" width="32%">
</div>


#### (2) Inference over the validation set

Runs all 100 stocks, all 7 timescales, all anchors in the val window (2026-01-01 to 2026-04-10)

```bash
python eval/infer_for_eval.py
python eval/cal_metrics.py
```

| Task | Prediction | Target |
|---|---|---|
| return | mean over K paths of the sum of per-bar log returns | sum of real per-bar log returns |
| vol | mean over K paths of the std (ddof=1) of per-bar log returns | std of real per-bar log returns |
| price | mean over K paths of the cumulative log return vs. anchor close | real cumulative log return |

Evaluating magnitude, risk or direction on your own data? See [docs/EVALUATION.md](docs/EVALUATION.md): which path statistic to use, fixed windows, cross-sectional ranking and calibration.

#### (3) 💹 Your own backtest

After inference over the whole validation set has finished (`results/infer_for_eval/raw/` is filled), if you are interested in real-world trading, we provide a backtest framework. Run the backtest directly on it:

```bash
python eval/backtest.py
python eval/backtest.py --top 20 --slip 5 --scales 5m,15m,1h
```

Rules:

- **Signal**: at every anchor, rank the stocks by the mean over the K sampled paths of the predicted window return.
- **Portfolio**: hold the top N with equal weight from the anchor close to the end of the forecast window, then rebalance at the next anchor. Windows do not overlap, so the returns of consecutive windows are chained. Stocks that stay in the top N are kept without trading.
- **Limit-up / limit-down**: a stock that closes limit-up at the anchor (or is in its first 5 listing days) cannot be bought and is skipped. A stock that is limit-down at the last bar of the window cannot be sold and is carried into the next window. Limits are 10% (20% for 300/301/688), a stock within 0.5% of the limit counts as sealed. ST stocks (5%) are not modelled.
- **T+1**: positions are bought at the close and sold in a later window, so it always holds.
- **Costs**: commission 2.5bp and transfer fee 0.1bp per side, stamp tax 5bp on sell, plus slippage (10bp per side by default). Costs are charged on the traded amount only. Lot size and market impact are ignored.
- **Benchmarks** over the same period: equal-weight mean and median of the 100 stocks per window (no costs), and CSI500 (daily closes, downloaded once with `akshare` and cached in `data/csi500_daily.csv`; if the download fails the benchmark is left out).

Results are written to `results/backtest_results/`

<div align="center">
<img src="results/backtest_results/backtest_top10.png" width="90%">
</div>

---

## Citation

If you use KiT in your research, please cite:

```bibtex
@article{kit2026,
  title={KiT: A Foundation Model for Financial Time-Series Forecasting using Diffusion Transformers},
  author={Boyu Zhang, Haorui Li},
  journal={arXiv preprint arXiv:2609.34507},
  year={2026}
}
```

## 💬 Community

Welcome to join the KiT WeChat group! The group QR code below is valid until 20 November 2026. If it has expired, add the assistant and we'll invite you. 

<div align="center">
<img src="assets/group_qr.jpg" width="200" alt="KiT WeChat group">
&nbsp;&nbsp;&nbsp;&nbsp;
<img src="assets/assitant.jpg" width="200" alt="KiT assistant">
<br>
<sub>WeChat Group &nbsp;|&nbsp; Assistant</sub>
</div>

## License

Released under the [AGPL-3.0](LICENSE) license.

```

---

### `requirements.txt`

```text
torch>=2.4
numpy
pandas
pyarrow
matplotlib   # plots written by eval/infer_for_pred.py and eval/backtest.py
akshare      # only to download CSI500 for eval/backtest.py (optional)

```

---

### `ckpt/README.md`

```markdown
# ckpt/

Put the model checkpoint here (contents are git-ignored):

```
ckpt/step_market_284M.pt     KiT-300M (283.7M params), EMA weights included
```

TODO: download link (cloud drive) will be added here and in the top-level README.

```

---

### `configs/dit_100m.yaml`

```yaml
model:
  d_model: 768
  n_layers: 13
  n_heads: 6
  ffn_hidden: 2048
  in_features: 5
  rope_theta: 10000.0
  n_registers: 4
  inst_vocab: 4096
  inst_dim: 512
  market_slots: 16
  sector_slots: 64
  scale_slots: 16
  t_emb_dim: 256
  clock_dim: 16
  sess_hidden: 256
  yday_dim: 8
  qk_norm: true
  attn_backend: auto
  use_activation_checkpointing: false
data:
  data_root: ''
  stats_path: ''
  Lc: 1024
  Lh: 128
  trunc_prob: 0.3
  trunc_min: 256
  scale_windows: 1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64
  stride: 0
  scale_strides: 1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10
  stride_jitter: 0.5
  soft_clip_c: 6.0
  vol_ema_half_life_days: 5.0
  temperature_tau: 0.9
  per_inst_cap: 0
  train_end: '2023-12-31'
  val_start: '2024-01-01'
  val_end: '2024-06-30'
  test_start: '2024-07-01'
  synthetic: false
  cache_max_inst: 64
  raw_1m_root: ''
  agg_timescales: 1m,5m,15m,30m,1h,2h,1d
  agg_workers: 8
train:
  global_batch: 1024
  micro_batch: 32
  lr: 0.0001
  warmup_steps: 2000
  total_steps: 400000
  decay_frac: 0.2
  min_lr: 1.0e-05
  beta1: 0.9
  beta2: 0.95
  eps: 1.0e-15
  weight_decay: 0.1
  grad_clip: 1.0
  ema_decay: 0.9999
  precision: bf16
  parallel: fsdp
  fsdp_sharding: grad_op
  inst_dropout: 0.1
  allcond_dropout: 0.05
  hist_dropout: 0.1
  compile: false
  seed: 42
  log_every: 10
  val_every: 1000
  val_batches: 8
  ckpt_every: 1000
  out_dir: runs/default
  resume: ''
infer:
  steps: 32
  solver: euler
  n_paths: 64
  cfg_w: 1.0
  hist_cfg_w: 1.0

```

---

### `configs/dit_300m.yaml`

```yaml
model:
  d_model: 1024
  n_layers: 21
  n_heads: 8
  ffn_hidden: 2816
  in_features: 5
  rope_theta: 10000.0
  n_registers: 4
  inst_vocab: 4096
  inst_dim: 512
  market_slots: 16
  sector_slots: 64
  scale_slots: 16
  t_emb_dim: 256
  clock_dim: 16
  sess_hidden: 256
  yday_dim: 8
  qk_norm: true
  attn_backend: auto
  use_activation_checkpointing: false
data:
  data_root: ''
  stats_path: ''
  Lc: 1024
  Lh: 128
  trunc_prob: 0.3
  trunc_min: 256
  scale_windows: 1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64
  stride: 0
  scale_strides: 1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10
  stride_jitter: 0.5
  soft_clip_c: 6.0
  vol_ema_half_life_days: 5.0
  temperature_tau: 0.9
  per_inst_cap: 0
  train_end: '2023-12-31'
  val_start: '2024-01-01'
  val_end: '2024-06-30'
  test_start: '2024-07-01'
  synthetic: false
  cache_max_inst: 64
  raw_1m_root: ''
  agg_timescales: 1m,5m,15m,30m,1h,2h,1d
  agg_workers: 8
train:
  global_batch: 1024
  micro_batch: 16
  lr: 0.00001
  warmup_steps: 2000
  total_steps: 400000
  decay_frac: 0.2
  min_lr: 1.0e-05
  beta1: 0.9
  beta2: 0.95
  eps: 1.0e-15
  weight_decay: 0.1
  grad_clip: 1.0
  ema_decay: 0.9999
  precision: bf16
  parallel: fsdp
  fsdp_sharding: grad_op
  inst_dropout: 0.1
  allcond_dropout: 0.05
  hist_dropout: 0.1
  compile: false
  seed: 42
  log_every: 10
  val_every: 1000
  val_batches: 8
  ckpt_every: 1000
  out_dir: runs/default
  resume: ''
infer:
  steps: 32
  solver: euler
  n_paths: 64
  cfg_w: 1.0
  hist_cfg_w: 1.0

```

---

### `configs/dit_30m.yaml`

```yaml
model:
  d_model: 512
  n_layers: 8
  n_heads: 4
  ffn_hidden: 1408
  in_features: 5
  rope_theta: 10000.0
  n_registers: 4
  inst_vocab: 4096
  inst_dim: 512
  market_slots: 16
  sector_slots: 64
  scale_slots: 16
  t_emb_dim: 256
  clock_dim: 16
  sess_hidden: 256
  yday_dim: 8
  qk_norm: true
  attn_backend: auto
  use_activation_checkpointing: false
data:
  data_root: ''
  stats_path: ''
  Lc: 1024
  Lh: 128
  trunc_prob: 0.3
  trunc_min: 256
  scale_windows: 1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64
  stride: 0
  scale_strides: 1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10
  stride_jitter: 0.5
  soft_clip_c: 6.0
  vol_ema_half_life_days: 5.0
  temperature_tau: 0.9
  per_inst_cap: 0
  train_end: '2023-12-31'
  val_start: '2024-01-01'
  val_end: '2024-06-30'
  test_start: '2024-07-01'
  synthetic: false
  cache_max_inst: 64
  raw_1m_root: ''
  agg_timescales: 1m,5m,15m,30m,1h,2h,1d
  agg_workers: 8
train:
  global_batch: 1024
  micro_batch: 64
  lr: 0.0002
  warmup_steps: 2000
  total_steps: 400000
  decay_frac: 0.2
  min_lr: 1.0e-05
  beta1: 0.9
  beta2: 0.95
  eps: 1.0e-15
  weight_decay: 0.1
  grad_clip: 1.0
  ema_decay: 0.9999
  precision: bf16
  parallel: fsdp
  fsdp_sharding: grad_op
  inst_dropout: 0.1
  allcond_dropout: 0.05
  hist_dropout: 0.1
  compile: false
  seed: 42
  log_every: 10
  val_every: 1000
  val_batches: 8
  ckpt_every: 1000
  out_dir: runs/default
  resume: ''
infer:
  steps: 32
  solver: euler
  n_paths: 64
  cfg_w: 1.0
  hist_cfg_w: 1.0

```

---

### `data/README.md`

```markdown
# data/

Put the 100-stock A-share demo dataset here (contents are git-ignored).

Expected layout:

```
data/
  instruments.json      market / sector / vocab_index of the 100 stocks
  stats.json            per-bucket normalisation statistics from training
  trade_dates.csv       A-share trading calendar
  ashare/{1m,5m,15m,30m,1h,2h,1d}/<code>.parquet
```

TODO: download link (cloud drive) will be added here and in the top-level README.

```

---

### `docs/EVALUATION.md`

```markdown
# Evaluating KiT: magnitude, risk and direction

KiT samples **K future paths** for every anchor. What you can read from them depends on the statistic
you compute. This note lists the choices that most often change evaluation results. The reference
implementation of every metric below is [`eval/cal_metrics.py`](../eval/cal_metrics.py).

## 1. Use the model's fixed windows

Each timescale has a fixed history length `Lc` and horizon `Lh`. They are part of the trained model, not
tunable inputs; a different window gives the model an input it was not trained on.

| Timescale | 1m | 5m | 15m | 30m | 1h | 2h | 1d |
|---|---|---|---|---|---|---|---|
| History `Lc` | 1200 | 960 | 800 | 640 | 400 | 360 | 250 |
| Horizon `Lh` | 120 | 96 | 64 | 40 | 20 | 20 | 20 |

For a horizon shorter than `Lh` (e.g. the next 12 bars), forecast with the full window and read the first
bars of each path. For daily questions use the `1d` timescale instead of rolling an intraday model across
the session.

## 2. Use an out-of-sample checkpoint

| Checkpoint | Training data | Out-of-sample from |
|---|---|---|
| `step_market_284M.pt` | 2016-01-01 to 2025-12-31 | 2026-01-01 |
| `step_market_284M_train260410.pt` | 2016-01-01 to 2026-04-10 | 2026-04-11 |

Evaluating `step_market_284M_train260410.pt` on January–April 2026 measures in-sample fit.

## 3. Magnitude: take the spread of the paths, not the size of their mean

Let `r[k, h]` be the log return of path `k` at bar `h` (relative to the previous bar; `P[k, -1]` is the
anchor close).

| Statistic | Formula | Use it? |
|---|---|---|
| Within-path volatility (official `vol`) | `mean_k( std_h(r[k, :], ddof=1) )` | Yes: volatility over the window |
| Expected absolute move | `mean_k( | sum_h r[k, :H] | )` | Yes: size of the move over the next `H` bars |
| Dispersion across paths | `std_k( sum_h r[k, :H] )` | Yes: uncertainty of the `H`-bar return |
| Size of the mean path | `| mean_k( sum_h r[k, :H] ) |` | **No** |

Averaging paths before taking the absolute value lets up-paths and down-paths cancel. The result is
systematically smaller than any single path's move, and the shrinkage depends on K (fewer paths cancel
less). It measures how confident the model is about **direction**, not how large the move will be.

On the live demo (100 A-shares, `1d`, January–November 2026, about 21,000 stock-days, next-day
horizon):

| Predicted magnitude | Mean predicted | Mean realized | Realized / predicted |
|---|---|---|---|
| `| mean_k r[k, 0] |` | 1.02% | 2.49% | 2.44× |
| `mean_k | r[k, 0] |` | 2.20% | 2.49% | 1.13× |
| `std_k( r[k, 0] )` | 2.55% | 2.49% | 0.98× |

Use enough paths for magnitude work: with K = 8 the per-anchor estimate is noisy; we use K ≥ 32.

```python
import numpy as np

def path_statistics(close_paths, anchor_close, horizon):
    """close_paths: [K, Lh] predicted closes; anchor_close: last real close before the forecast."""
    log_prices = np.log(np.concatenate([np.full((len(close_paths), 1), anchor_close), close_paths], axis=1))
    r = np.diff(log_prices, axis=1)              # per-bar log returns, [K, Lh]
    window = r[:, :horizon].sum(axis=1)          # H-bar return of each path, [K]
    return {
        "volatility": r.std(axis=1, ddof=1).mean(),     # official vol, full window
        "expected_abs_move": np.abs(window).mean(),
        "dispersion": window.std(ddof=1),
        "mean_return": window.mean(),                   # direction signal; not a magnitude
    }
```

## 4. Rank across stocks at each anchor

The paper's metrics are **cross-sectional**: at each anchor, correlate predictions with outcomes across
stocks (Spearman for RankIC), then average over anchors. A correlation over time for a single
instrument answers a different question (volatility timing for that stock) and has far fewer
independent observations; with about 180 daily anchors, quintile means rest on about 36 points each and
the middle buckets are within noise.

Always compare with a simple baseline. For risk, the natural one is trailing realized volatility. On the
live demo, the daily cross-sectional Spearman with realized volatility is:

| Horizon | KiT predicted volatility | Trailing 20-day volatility | Days KiT ranks better |
|---|---|---|---|
| Next day (absolute return) | 0.34 | 0.30 | 67% |
| Next 5 days | 0.54 | 0.47 | 79% |
| Next 20 days | 0.63 | 0.53 | 89% |

The live numbers and charts are on the overview page of the
[demo](https://trading.etfnav.org/?lang=en) ("KiT risk forecasts").

## 5. Evaluate direction separately

`mean_return` is a ranking signal. Evaluate it as a cross-sectional RankIC or a ranked portfolio over
the forecast window (see `eval/backtest.py`), not as the hit rate of one series. Next-bar hit rates near
50% on a single stock are expected and say little about the ranking signal. If you report hit rates,
include the naive baselines of the same sample (always up, always down).

Magnitude and direction answer different questions and can disagree: a stock can be ranked high-risk
with no clear direction. For position sizing, volatility filters and risk budgets, use the magnitude
statistics in section 3.

## 6. Calibrating the level

Ranking metrics ignore the level of the forecast. If a horizon needs calibrated levels (e.g. MAE in
percent, or volatility targeting), fit a monotone map on a held-out window and apply it to later data:
a single scale factor `realized / predicted`, or isotonic regression. A monotone map leaves the ranking,
and therefore RankIC and the quintiles, unchanged. Use one of the statistics in section 3 first; most
of an apparent under-forecast disappears once the mean-path statistic is replaced.

```

---

### `eval/backtest.py`

```python
"""Cross-sectional stock selection backtest on the results of infer_for_eval.py.

For every scale and anchor, rank the stocks by the mean predicted window return, hold the top N
with equal weight until the window ends, then chain the windows. A-share rules are applied:
  * buy at the anchor close; skipped if the stock closes limit-up or is in its first 5 listing days
  * sell at the last bar of the window; if it is limit-down there, the position is carried over
  * T+1 holds automatically (buy at the close, sell in a later window)
  * costs: commission 2.5bp + transfer fee 0.1bp per side, stamp tax 5bp on sell, slippage per side
Stocks that stay in the top N are kept (no trading). For 1m (half-day windows) everything is sold
at the window end and bought again at the next close.

Usage:
  python eval/backtest.py [--top 10] [--slip 10] [--scales 1m,5m,...]

Output (results/backtest_results/):
  backtest_top<N>.png   equity curves for 1m..2h vs. 100-stock mean / median and CSI500
  summary_top<N>.csv    one row per scale
CSI500 daily closes are downloaded once with akshare and cached in data/csi500_daily.csv.
"""
import argparse
import glob
import os
import re
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "results" / "infer_for_eval" / "raw"
DAILY = ROOT / "data" / "ashare" / "1d"
INDEX_CACHE = ROOT / "data" / "csi500_daily.csv"
OUT = ROOT / "results" / "backtest_results"
SCALES = ["1m", "5m", "15m", "30m", "1h", "2h", "1d"]
PLOT_SCALES = SCALES[:6]
EPS = 0.005          # within 0.5% of the limit counts as sealed

C = dict(top="#2a78d6", mean="#eb6834", median="#1baf7a", idx="#e87ba4",
         ink="#0b0b0b", ink2="#52514e", grid="#e6e5e1", bg="#fcfcfb")


def cost_rates(slip_bp):
    comm, transfer, stamp = 2.5, 0.1, 5.0
    return (comm + transfer + slip_bp) * 1e-4, (comm + transfer + stamp + slip_bp) * 1e-4


def limit_rate(inst):
    return 0.20 if inst.split(".")[0].startswith(("688", "689", "300", "301")) else 0.10


class Daily:
    """Daily closes of the universe, used for limit-up / limit-down checks."""

    def __init__(self, insts):
        self.d = {}
        for it in insts:
            df = pd.read_parquet(DAILY / f"{it}.parquet", columns=["datetime", "close"])
            self.d[it] = (df["datetime"].dt.normalize().values, df["close"].to_numpy(float))

    def prev_close(self, inst, date):
        dates, close = self.d[inst]
        i = np.searchsorted(dates, np.datetime64(date), side="left")
        return close[i - 1] if i > 0 else np.nan

    def buy_blocked(self, inst, date):
        dates, close = self.d[inst]
        i = np.searchsorted(dates, np.datetime64(date), side="left")
        if i >= len(dates) or dates[i] != np.datetime64(date) or i < 5:
            return True
        return close[i] / close[i - 1] - 1 >= limit_rate(inst) - EPS

    def sell_blocked(self, inst, end_ts, last_close):
        pc = self.prev_close(inst, end_ts.normalize())
        if not np.isfinite(pc) or not np.isfinite(last_close):
            return False
        return last_close / pc - 1 <= -limit_rate(inst) + EPS


def load_windows(scale):
    rows = []
    for f in sorted(glob.glob(str(RAW / scale / "*.npz"))):
        z = np.load(f, allow_pickle=True)
        act = np.exp(z["act_bar_ret"].astype(np.float64).sum(-1)) - 1
        sig = z["pred_bar_ret"].astype(np.float64).sum(-1).mean(1)
        ok = np.isfinite(act) & np.isfinite(sig)
        rows.append(dict(
            anchor=pd.Timestamp(re.search(r"_(\d{8})_", f).group(1)),
            end=pd.Timestamp(z["fut_ts"].max()),
            insts=[str(s) for s in z["inst"][ok]], sig=sig[ok], act=act[ok],
            last_close=z["act_ohlcv"][ok, -1, 3].astype(np.float64)))
    for r in rows:
        r["pos"] = {n: i for i, n in enumerate(r["insts"])}
    return rows


def simulate(scale, rows, daily, top, slip_bp, tradable=True, costs=True):
    """Returns the equity curve after each window, the final equity after liquidation, and stats."""
    buy_rate, sell_rate = cost_rates(slip_bp) if costs else (0.0, 0.0)
    keep_overlap = scale != "1m"
    cash, hold = 1.0, {}          # hold: inst -> position value
    curve, stats = [], []
    prev = None
    for r in rows:
        order = list(np.array(r["insts"])[np.argsort(-r["sig"])])
        cand = [n for n in order if not (tradable and daily.buy_blocked(n, r["anchor"].normalize()))]
        target = cand[:top]
        top_limit_up = np.mean([daily.buy_blocked(n, r["anchor"].normalize()) for n in order[:top]])
        stuck, traded = 0, 0.0
        for n in list(hold):                      # sell names that are no longer wanted
            if keep_overlap and n in target:
                continue
            blocked = (tradable and prev is not None and n in prev["pos"] and
                       daily.sell_blocked(n, prev["end"], prev["last_close"][prev["pos"][n]]))
            if blocked:
                stuck += 1
                continue
            cash += hold[n] * (1 - sell_rate)
            traded += hold[n]
            del hold[n]
        new = [n for n in target if n not in hold]    # buy the missing names with the available cash
        if new:
            equity = cash + sum(hold.values())
            per = min(equity / top, cash / (1 + buy_rate) / len(new))
            for n in new:
                hold[n] = per
                cash -= per * (1 + buy_rate)
                traded += per
        for n in list(hold):                      # window return
            hold[n] *= 1 + (r["act"][r["pos"][n]] if n in r["pos"] else 0.0)
        curve.append(cash + sum(hold.values()))
        stats.append(dict(turnover=traded, stuck=stuck, top_limit_up=top_limit_up))
        prev = r
    final = curve[-1] - sum(hold.values()) * sell_rate
    return np.array(curve), final, pd.DataFrame(stats)


def universe_chain(rows, fn):
    eq, out = 1.0, []
    for r in rows:
        eq *= 1 + fn(r["act"])
        out.append(eq)
    return np.array(out)


def max_dd(curve):
    c = np.concatenate([[1.0], curve])
    return (c / np.maximum.accumulate(c) - 1).min()


def load_csi500():
    if not INDEX_CACHE.exists():
        try:
            import akshare as ak
            ak.stock_zh_index_daily(symbol="sh000905")[["date", "close"]].to_csv(INDEX_CACHE, index=False)
        except Exception as e:
            print(f"CSI500 not available ({e!r}); it will be left out. Install akshare or provide {INDEX_CACHE}")
            return None
    return pd.read_csv(INDEX_CACHE, parse_dates=["date"]).set_index("date")["close"]


def style(ax):
    ax.set_facecolor(C["bg"])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(C["grid"])
    ax.grid(axis="y", color=C["grid"], lw=0.8)
    ax.tick_params(colors=C["ink2"], labelsize=8, length=0)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=10, help="number of stocks held")
    ap.add_argument("--slip", type=float, default=10.0, help="slippage per side, bp")
    ap.add_argument("--scales", default=",".join(SCALES))
    args = ap.parse_args()

    scales = [s for s in args.scales.split(",") if s in SCALES and glob.glob(str(RAW / s / "*.npz"))]
    if not scales:
        raise SystemExit(f"No inference results found in {RAW}. Run eval/infer_for_eval.py first.")
    idx = load_csi500()
    data = {}
    daily = None
    for s in scales:
        rows = load_windows(s)
        daily = daily or Daily(rows[0]["insts"])
        net, net_final, st = simulate(s, rows, daily, args.top, args.slip)
        gross, _, _ = simulate(s, rows, daily, args.top, args.slip, costs=False)
        _, naive_final, _ = simulate(s, rows, daily, args.top, args.slip, tradable=False)
        data[s] = dict(rows=rows, net=net, net_final=net_final, gross=gross, st=st, naive=naive_final,
                       mean=universe_chain(rows, np.mean), median=universe_chain(rows, np.median))
        print(f"{s}: {len(rows)} windows, net {net_final - 1:+.1%}")

    def idx_ret(rows):
        if idx is None:
            return np.nan
        return (idx[idx.index <= rows[-1]["end"].normalize()].iloc[-1] /
                idx[idx.index <= rows[0]["anchor"]].iloc[-1] - 1)

    t_start = min(d["rows"][0]["anchor"] for d in data.values())
    t_end = max(d["rows"][-1]["end"] for d in data.values())
    if idx is not None:
        base = idx[idx.index <= t_start].iloc[-1]
        idx_plot = idx[(idx.index >= t_start) & (idx.index <= t_end.normalize())]

    fig, axes = plt.subplots(2, 3, figsize=(16, 9.5), facecolor=C["bg"])
    for ax in axes.ravel():
        ax.axis("off")
    summary = []
    for s in scales:
        d = data[s]
        rows = d["rows"]
        if s in PLOT_SCALES:
            ax = axes.ravel()[PLOT_SCALES.index(s)]
            ax.axis("on")
            style(ax)
            x = np.concatenate([[rows[0]["anchor"].to_datetime64()], [r["end"].to_datetime64() for r in rows]])
            one = lambda c: np.concatenate([[1.0], c]) - 1
            if idx is not None:
                ax.plot(idx_plot.index + pd.Timedelta(hours=15), idx_plot / base - 1, color=C["idx"], lw=1.4,
                        label="CSI500")
            ax.plot(x, one(d["mean"]), color=C["mean"], lw=1.4, label="100-stock mean")
            ax.plot(x, one(d["median"]), color=C["median"], lw=1.4, label="100-stock median")
            ax.plot(x, one(d["gross"]), color=C["top"], lw=1.6, ls="--", label=f"KiT top{args.top}, no costs")
            ax.plot(x, one(d["net"]), color=C["top"], lw=2.2, label=f"KiT top{args.top}, net of costs")
            ax.axhline(0, color=C["ink2"], lw=0.6)
            ax.set_title(f"{s}   net {d['net_final'] - 1:+.1%}   (CSI500 {idx_ret(rows):+.1%})",
                         loc="left", fontsize=11, color=C["ink"])
        st = d["st"]
        summary.append(dict(
            scale=s, windows=len(rows), start=rows[0]["anchor"].date(), end=rows[-1]["end"].date(),
            net=d["net_final"] - 1, no_costs=d["gross"][-1] - 1, no_limit_filter=d["naive"] - 1,
            mean_100=d["mean"][-1] - 1, median_100=d["median"][-1] - 1, csi500=idx_ret(rows),
            max_drawdown=max_dd(d["net"]), two_way_turnover_per_window=st["turnover"].mean(),
            top_limit_up_share=st["top_limit_up"].mean(), stuck_per_window=st["stuck"].mean()))

    OUT.mkdir(parents=True, exist_ok=True)
    h, l = next(ax for ax in axes.ravel() if ax.lines).get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=5, frameon=False, fontsize=11, labelcolor=C["ink"])
    fig.suptitle(f"KiT top {args.top} of 100 A-shares, equal weight, limit-up/down and A-share costs applied "
                 f"(slippage {args.slip:g}bp/side)", x=0.01, ha="left", fontsize=14, color=C["ink"])
    fig.tight_layout(rect=(0, 0.05, 1, 0.96))
    fig.savefig(OUT / f"backtest_top{args.top}.png", dpi=130, facecolor=C["bg"])
    pd.DataFrame(summary).to_csv(OUT / f"summary_top{args.top}.csv", index=False, float_format="%.4f")
    print(f"Saved to {OUT}")


if __name__ == "__main__":
    main()

```

---

### `eval/cal_metrics.py`

```python
#!/usr/bin/env python
"""Compute three cross-sectional metrics (return, volatility, price path) from infer_for_eval.py results.

Needs only numpy / pandas. Metrics are computed per anchor over all stocks, then averaged over anchors:
  return  pred = sum of per-bar log returns over Lh, averaged over K paths; actual = same sum on real bars
  vol     pred = std (ddof=1) of per-bar log returns, averaged over K paths; actual = same on real bars
  price   pred = mean over K paths of cumulative log return vs. anchor close [N,Lh]; actual = real cumulative
          log return [N,Lh]. Correlation is taken at each future bar, then averaged over bars.
          (Raw prices would be dominated by price level, hence cumulative log returns.)
Each is reported as IC (Pearson) and RankIC (Spearman), plus std across anchors and ICIR = mean/std.

Output (default <results/infer_for_eval>/metrics/):
  metrics_summary.csv     one row per scale (anchor average) + ALL row (equal weight per scale)
  metrics_by_anchor.csv   one row per anchor
  metrics.json            both tables + per-bar price IC/RankIC (averaged over anchors per scale)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SCALES = ("1m", "5m", "15m", "30m", "1h", "2h", "1d")
METRICS = ("ret", "vol", "price")
FNAME = re.compile(r"^(?P<scale>\w+?)_(?P<date>\d{8})_k(?P<k>\d+)_s(?P<s>\d+)\.npz$")


def _rank(a: np.ndarray) -> np.ndarray:
    """Average rank (ties averaged), so Spearman = Pearson of ranks."""
    return pd.Series(a).rank(method="average").to_numpy(dtype=np.float64)


def pearson(a, b) -> float:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if len(a) < 3 or not (np.isfinite(a).all() and np.isfinite(b).all()):
        return float("nan")
    if a.std() == 0 or b.std() == 0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


def spearman(a, b) -> float:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if len(a) < 3:
        return float("nan")
    return pearson(_rank(a), _rank(b))


def cs_corr_per_bar(pred: np.ndarray, act: np.ndarray, fn) -> np.ndarray:
    """pred/act [N,Lh]: cross-sectional correlation at each bar -> [Lh]."""
    return np.array([fn(pred[:, h], act[:, h]) for h in range(pred.shape[1])])


def nanmean(x) -> float:
    x = np.asarray(x, dtype=np.float64)
    x = x[np.isfinite(x)]
    return float(x.mean()) if x.size else float("nan")


def anchor_metrics(z) -> dict:
    """The three metrics for one anchor; z is the npz content."""
    bar = z["pred_bar_ret"].astype(np.float64)               # [N,K,Lh]
    act_bar = z["act_bar_ret"].astype(np.float64)            # [N,Lh]

    pred_ret = bar.sum(axis=-1).mean(axis=1)                 # [N]
    act_ret = act_bar.sum(axis=-1)
    pred_vol = bar.std(axis=-1, ddof=1).mean(axis=1)
    act_vol = act_bar.std(axis=-1, ddof=1)
    pred_cum = bar.cumsum(axis=-1).mean(axis=1)              # [N,Lh]
    act_cum = act_bar.cumsum(axis=-1)

    price_ic = cs_corr_per_bar(pred_cum, act_cum, pearson)
    price_rk = cs_corr_per_bar(pred_cum, act_cum, spearman)
    return {
        "n": int(bar.shape[0]), "Lh": int(bar.shape[-1]),
        "ret_ic": pearson(pred_ret, act_ret), "ret_rankic": spearman(pred_ret, act_ret),
        "vol_ic": pearson(pred_vol, act_vol), "vol_rankic": spearman(pred_vol, act_vol),
        "price_ic": nanmean(price_ic), "price_rankic": nanmean(price_rk),
        "_price_bar_ic": price_ic, "_price_bar_rankic": price_rk,
    }


def find_files(raw: Path, k: int, steps: int):
    files = []
    for p in sorted(raw.rglob("*.npz")):
        m = FNAME.match(p.name)
        if m and ".tmp" not in p.name:
            files.append((m["scale"], m["date"], int(m["k"]), int(m["s"]), p))
    if not files:
        raise SystemExit(f"{raw}  has no inference result npz files; run infer_for_eval.py first")
    cfgs = sorted({(f[2], f[3]) for f in files})
    if k > 0 or steps > 0:
        files = [f for f in files if (k <= 0 or f[2] == k) and (steps <= 0 or f[3] == steps)]
    elif len(cfgs) > 1:
        raise SystemExit(f"directory mixes several (K,steps): {cfgs}; choose with --k / --steps")
    if not files:
        raise SystemExit(f"no results match K={k} steps={steps}; available: {cfgs}")
    return files


def summarize(df: pd.DataFrame) -> dict:
    row = {"n_anchors": len(df), "n_pairs": int(df["n"].sum())}
    for m in METRICS:
        for kind in ("ic", "rankic"):
            col = f"{m}_{kind}"
            v = df[col].to_numpy(dtype=np.float64)
            v = v[np.isfinite(v)]
            mean = float(v.mean()) if v.size else float("nan")
            std = float(v.std(ddof=1)) if v.size > 1 else float("nan")
            row[col] = mean
            row[f"{col}_std"] = std
            row[f"{col}_icir"] = mean / std if std and np.isfinite(std) and std > 0 else float("nan")
    return row


def print_table(summary: pd.DataFrame) -> None:
    cols = ["scale", "n_anchors", "n_pairs"] + [f"{m}_{k}" for m in METRICS for k in ("ic", "rankic")]
    names = {"ret_ic": "retIC", "ret_rankic": "retRank", "vol_ic": "volIC", "vol_rankic": "volRank",
             "price_ic": "priceIC", "price_rankic": "priceRank"}
    hdr = f"{'scale':5} {'anch':>4} {'pairs':>6} " + " ".join(f"{names[c]:>9}" for c in cols[3:])
    print("\n" + hdr)
    print("-" * len(hdr))
    for _, r in summary.iterrows():
        print(f"{r['scale']:5} {int(r['n_anchors']):4d} {int(r['n_pairs']):6d} "
              + " ".join(f"{r[c]:+9.4f}" for c in cols[3:]))


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="KiT inference results -> IC and RankIC of return/volatility/price series")
    ap.add_argument("--results", type=Path, default=Path(__file__).resolve().parents[1] / "results" / "infer_for_eval",
                    help="output directory of infer_for_eval.py (contains raw/)")
    ap.add_argument("--out", type=Path, default=None, help="metrics output directory, default <results/infer_for_eval>/metrics")
    ap.add_argument("--scales", default=",".join(SCALES))
    ap.add_argument("--k", type=int, default=0, help="use only results with this K, 0=no limit (may be omitted if the directory has only one)")
    ap.add_argument("--steps", type=int, default=0, help="use only results with this number of Euler steps, 0=no limit")
    args = ap.parse_args()

    out = args.out or (args.results / "metrics")
    scales = [s.strip() for s in args.scales.split(",") if s.strip()]
    files = [f for f in find_files(args.results / "raw", args.k, args.steps) if f[0] in scales]
    if not files:
        raise SystemExit(f"no results for {scales}")

    rows, bar_curves = [], {}
    for scale, date, k, steps, path in files:
        with np.load(path) as z:
            m = anchor_metrics(z)
        anchor = f"{date[:4]}-{date[4:6]}-{date[6:]}"
        bar_curves.setdefault(scale, []).append((m.pop("_price_bar_ic"), m.pop("_price_bar_rankic")))
        rows.append({"scale": scale, "anchor": anchor, **m})

    by_anchor = pd.DataFrame(rows)
    by_anchor["_o"] = by_anchor["scale"].map({s: i for i, s in enumerate(SCALES)})
    by_anchor = by_anchor.sort_values(["_o", "anchor"]).drop(columns="_o").reset_index(drop=True)

    srows = []
    for scale in [s for s in SCALES if s in set(by_anchor["scale"])]:
        srows.append({"scale": scale, **summarize(by_anchor[by_anchor["scale"] == scale])})
    summary = pd.DataFrame(srows)
    # ALL: equal weight per scale (average anchors within a scale first)
    allrow = {"scale": "ALL", "n_anchors": int(summary["n_anchors"].sum()),
              "n_pairs": int(summary["n_pairs"].sum())}
    for c in summary.columns:
        if c not in ("scale", "n_anchors", "n_pairs"):
            allrow[c] = nanmean(summary[c])
    summary = pd.concat([summary, pd.DataFrame([allrow])], ignore_index=True)

    out.mkdir(parents=True, exist_ok=True)
    summary.to_csv(out / "metrics_summary.csv", index=False, float_format="%.6f")
    by_anchor.to_csv(out / "metrics_by_anchor.csv", index=False, float_format="%.6f")
    curves = {}
    for scale, lst in bar_curves.items():
        curves[scale] = {
            "price_ic_by_bar": np.nanmean(np.stack([a for a, _ in lst]), axis=0).tolist(),
            "price_rankic_by_bar": np.nanmean(np.stack([b for _, b in lst]), axis=0).tolist(),
        }
    (out / "metrics.json").write_text(json.dumps({
        "summary": json.loads(summary.to_json(orient="records")),
        "by_anchor": json.loads(by_anchor.to_json(orient="records")),
        "price_by_bar": curves,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print_table(summary)
    print(f"\nwrote {out / 'metrics_summary.csv'}")
    print(f"wrote {out / 'metrics_by_anchor.csv'}")
    print(f"wrote {out / 'metrics.json'}")


if __name__ == "__main__":
    main()

```

---

### `eval/infer_for_eval.py`

```python
#!/usr/bin/env python
"""KiT inference on 100 A-share stocks over all anchors in the val window; saves full per-anchor results.

Inference only, no metrics (see cal_metrics.py). Defaults run the full set:
100 stocks x 7 scales x val window 2026-01-01 .. 2026-04-10, K=16 paths, 32 Euler steps, bf16.

Usage:
  python eval/infer_for_eval.py

Re-running the same command skips finished anchors, so it resumes after an interruption.

Anchors: per scale, one anchor every ceil(Lh / bars_per_day) trading days, taken at the day's close.
The last Lh worth of days is left so the future window stays inside the val window.

One npz per anchor: results/infer_for_eval/raw/<scale>/<scale>_<YYYYMMDD>_k16_s32.npz
  inst         [N]          stock codes
  prev_close   [N]          close of the last context bar
  prev_ema     [N]          volume EMA at the first future bar
  half_life_bars            volume EMA half-life (bars)
  pred_feat    [N,K,Lh,5]   denormalized features r_gap,r_body,r_up,r_dn,v (float16)
  pred_bar_ret [N,K,Lh]     per-bar log return = r_gap + r_body (float32)
  act_ohlcv    [N,Lh,5]     actual future open,high,low,close,volume (float32, adjusted)
  act_bar_ret  [N,Lh]       actual per-bar log return
  fut_ts       [N,Lh]       future bar timestamps (datetime64[ns])
Stocks with missing bars on the anchor day, fewer than Lh future bars, or bad data are dropped from that anchor.
"""
from __future__ import annotations

import os

# avoid duplicate libiomp abort on Windows
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))  # make kit_v1 importable


def _rel(p: Path) -> str:
    """Path relative to the repo root."""
    p = Path(p).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.name
SCALES = ("1m", "5m", "15m", "30m", "1h", "2h", "1d")
MARKET = "ashare"


def plan_anchors(days: np.ndarray, lo: str, hi: str, horizon_days: int, stride: int) -> list[str]:
    """Pick one anchor every `stride` trading days in [lo, hi], leaving horizon_days at the end."""
    span = days[(days >= np.datetime64(lo)) & (days <= np.datetime64(hi))]
    usable = span[:-horizon_days] if 0 < horizon_days < len(span) else span[:0]
    return [str(d) for d in usable[::max(1, int(stride))]]


def load_frames(data_root: Path, codes: list[str], scale: str,
                earliest_end: pd.Timestamp, keep_bars: int) -> dict[str, pd.DataFrame]:
    """Load each stock's parquet; keep keep_bars before the first anchor and everything after."""
    cols = ["datetime", "open", "high", "low", "close", "volume"]
    out = {}
    for code in codes:
        df = pd.read_parquet(data_root / MARKET / scale / f"{code}.parquet", columns=cols)
        ts = pd.DatetimeIndex(df["datetime"])
        hi = int(ts.searchsorted(earliest_end, side="right"))
        out[code] = df.iloc[max(0, hi - int(keep_bars)):].reset_index(drop=True)
    return out


def run_anchor(model, frames, instruments, codes, scale, anchor, Lc, Lh, stats, cfg,
               tdays, val_hi, k_paths, steps, chunk, seed, device):
    from kit_v1.infer import denormalize_paths, flow_sample, prepare_inference_window

    end = pd.Timestamp(anchor) + pd.Timedelta(hours=15)
    hi = pd.Timestamp(val_hi).normalize()
    wins = []
    for code in codes:
        df = frames[code]
        try:
            win = prepare_inference_window(
                df, MARKET, scale, Lc=Lc, Lh=Lh, stats=stats,
                soft_clip_c=cfg.data.soft_clip_c,
                half_life_days=cfg.data.vol_ema_half_life_days, end_ts=end,
                sector_id=int(instruments[code].get("sector", 0)),
                inst_id=int(instruments[code].get("vocab_index", 0)),
                trading_days=tdays,
            )
        except ValueError:
            continue
        ctx_last = pd.Timestamp(win["ctx_timestamps"][-1])
        if ctx_last.normalize() != pd.Timestamp(anchor):
            continue                        # no bars on the anchor day (e.g. suspended)
        fut = df.loc[pd.DatetimeIndex(df["datetime"]) > ctx_last].head(Lh)
        if len(fut) < Lh or pd.Timestamp(fut["datetime"].iloc[-1]).normalize() > hi:
            continue
        prev_close = float(win["prev_close"])
        closes = fut["close"].to_numpy(dtype=np.float64)
        if prev_close <= 0 or np.any(closes <= 0) or not np.isfinite(closes).all():
            continue
        act_bar_ret = np.diff(np.log(np.concatenate([[prev_close], closes])))
        if not np.isfinite(act_bar_ret).all():
            continue
        wins.append((code, win, fut, act_bar_ret))
    if not wins:
        return None

    x = torch.cat([w["x_ctx"] for _, w, _, _ in wins], dim=0)
    cond = {k: torch.cat([w["cond"][k] for _, w, _, _ in wins], dim=0)
            for k in wins[0][1]["cond"]}
    paths = flow_sample(
        model, x, cond, Lh=Lh, steps=int(steps), solver="euler", n_paths=int(k_paths),
        generator=torch.Generator().manual_seed(int(seed)), device=device,
        chunk_size=int(chunk), precision="bf16",
    )
    feats = denormalize_paths(paths, MARKET, scale, stats, c=cfg.data.soft_clip_c)  # [N,K,Lh,5]
    ohlcv = ["open", "high", "low", "close", "volume"]
    return {
        "inst": np.array([c for c, _, _, _ in wins]),
        "prev_close": np.array([w["prev_close"] for _, w, _, _ in wins], dtype=np.float64),
        "prev_ema": np.array([w["prev_ema"] for _, w, _, _ in wins], dtype=np.float64),
        "half_life_bars": np.float64(wins[0][1]["half_life_bars"]),
        "pred_feat": np.asarray(feats, dtype=np.float16),
        "pred_bar_ret": np.asarray(feats[..., 0] + feats[..., 1], dtype=np.float32),
        "act_ohlcv": np.stack([f[ohlcv].to_numpy(dtype=np.float32) for _, _, f, _ in wins]),
        "act_bar_ret": np.stack([a for _, _, _, a in wins]).astype(np.float32),
        "fut_ts": np.stack([pd.DatetimeIndex(f["datetime"]).to_numpy(dtype="datetime64[ns]")
                            for _, _, f, _ in wins]),
    }


def save_npz(path: Path, row: dict) -> None:
    """Write to a temp file, then replace atomically."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.stem + ".tmp.npz")
    np.savez_compressed(tmp, **row)
    os.replace(tmp, path)


def is_valid_npz(path: Path) -> bool:
    try:
        with np.load(path) as z:
            return "pred_bar_ret" in z.files
    except Exception:
        return False


def fmt_dur(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 3600}h{sec % 3600 // 60:02d}m"


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    ap = argparse.ArgumentParser(description="KiT inference: all anchors in the val window, saving per-anchor results")
    ap.add_argument("--data-root", type=Path, default=ROOT / "data")
    ap.add_argument("--ckpt", type=Path, default=ROOT / "ckpt" / "step_market_284M.pt")
    ap.add_argument("--out", type=Path, default=ROOT / "results" / "infer_for_eval")
    ap.add_argument("--scales", default=",".join(SCALES))
    ap.add_argument("--val-lo", default="2026-01-01", help="val window start")
    ap.add_argument("--val-hi", default="2026-04-10", help="val window end (the future window must also fall within it)")
    ap.add_argument("--anchor-stride", default="auto",
                    help="anchor stride (trading days). auto=ceil(Lh/bars per day), tiling non-overlapping prediction windows; an integer is also accepted")
    ap.add_argument("--max-anchors", type=int, default=0, help="take at most the first N anchors per scale, 0 = all (for smoke tests)")
    ap.add_argument("--paths", type=int, default=16, help="number of sampled paths K per sample")
    ap.add_argument("--steps", type=int, default=32, help="number of Euler integration steps")
    ap.add_argument("--chunk", type=int, default=0,
                    help="forward batch chunk size (sequences). 0=auto by GPU memory (8GB:16, 16GB:48, 40GB:128, 70GB+:256)")
    ap.add_argument("--max-inst", type=int, default=0, help="take only the first N instruments, 0 = all (for smoke tests)")
    ap.add_argument("--shard", default="0/1",
                    help="shard i/n: split all anchor jobs into n cost-balanced parts; this process runs only part i (for multi-GPU)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    args = ap.parse_args()

    from kit_v1.data.calendar import bars_per_day, load_trading_days
    from kit_v1.data.normalize import load_stats
    from kit_v1.infer import load_model_and_config

    scales = tuple(s.strip() for s in args.scales.split(",") if s.strip())
    bad = [s for s in scales if s not in SCALES]
    if bad:
        raise SystemExit(f"unknown scales: {bad}; choices: {SCALES}")

    data_root = args.data_root
    instruments = json.loads((data_root / "instruments.json").read_text(encoding="utf-8"))
    codes = [c for c in sorted(instruments)
             if (data_root / MARKET / "1d" / f"{c}.parquet").is_file()]
    if args.max_inst > 0:
        codes = codes[: args.max_inst]
    if not codes:
        raise SystemExit(f"{data_root} has no usable instruments")

    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise SystemExit("CUDA requested, but torch.cuda.is_available() is False")

    t0 = time.time()
    model, cfg = load_model_and_config(str(args.ckpt), "tiny", args.seed)
    model.to(device).eval()
    stats = load_stats(data_root / "stats.json")
    tdays = load_trading_days(data_root / "trade_dates.csv")
    if tdays is None:
        raise SystemExit(f"missing trading-day table: {data_root / 'trade_dates.csv'}")

    if args.chunk <= 0:
        gb = torch.cuda.get_device_properties(device).total_memory / 2**30 if device.type == "cuda" else 0
        args.chunk = 256 if gb >= 70 else 128 if gb >= 38 else 48 if gb >= 15 else 16
    K, S = int(args.paths), int(args.steps)
    print(f"device={device} inst={len(codes)} K={K} steps={S} chunk={args.chunk} "
          f"ckpt={args.ckpt.name} val={args.val_lo}..{args.val_hi}", flush=True)

    jobs = []   # (scale, anchor, ai, Lc, Lh)
    for scale in scales:
        Lc, Lh = cfg.data.window_for(scale)
        hdays = int(math.ceil(Lh / bars_per_day(MARKET, scale)))
        stride = hdays if args.anchor_stride == "auto" else int(args.anchor_stride)
        anchors = plan_anchors(tdays, args.val_lo, args.val_hi, hdays, stride)
        if args.max_anchors > 0:
            anchors = anchors[: args.max_anchors]
        if not anchors:
            raise SystemExit(f"{scale} has no usable anchors within {args.val_lo}..{args.val_hi}")
        print(f"  {scale:3s} Lc={Lc} Lh={Lh} anchors {len(anchors)} (stride={stride}d)")
        jobs += [(scale, a, i, Lc, Lh) for i, a in enumerate(anchors)]

    si, sn = (int(x) for x in args.shard.split("/"))
    if sn > 1:
        # greedy split by sequence length (cost ~ Lc+Lh) to balance shards
        load, owner = [0.0] * sn, {}
        for j in sorted(jobs, key=lambda j: -(j[3] + j[4])):
            m = load.index(min(load))
            owner[j] = m
            load[m] += j[3] + j[4]
        jobs = [j for j in jobs if owner[j] == si]
        print(f"shard {si}/{sn}: {len(jobs)} anchor jobs", flush=True)

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / (f"infer_meta_shard{si}.json" if sn > 1 else "infer_meta.json")).write_text(json.dumps({
        "ckpt": _rel(args.ckpt), "ckpt_name": args.ckpt.name, "data_root": _rel(data_root),
        "market": MARKET, "codes": codes, "scales": scales,
        "val_lo": args.val_lo, "val_hi": args.val_hi, "anchor_stride": args.anchor_stride,
        "k_paths": K, "steps": S, "solver": "euler", "precision": "bf16",
        "seed": args.seed, "train_end": cfg.data.train_end, "val_start": cfg.data.val_start,
        "n_jobs_this_shard": len(jobs), "shard": args.shard, "device": str(device),
        "device_type": device.type,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    def npz_path(scale, anchor):
        return args.out / "raw" / scale / f"{scale}_{anchor.replace('-', '')}_k{K}_s{S}.npz"

    todo = [j for j in jobs if not (npz_path(j[0], j[1]).is_file() and is_valid_npz(npz_path(j[0], j[1])))]
    print(f"{len(jobs)} anchor jobs in total, {len(jobs) - len(todo)} done, {len(todo)} to run", flush=True)

    loaded_scale, frames = None, {}
    t_run, done = time.time(), 0
    for ji, (scale, anchor, ai, Lc, Lh) in enumerate(jobs, 1):
        path = npz_path(scale, anchor)
        if (scale, anchor, ai, Lc, Lh) not in todo:
            continue
        if loaded_scale != scale:
            earliest = min(pd.Timestamp(j[1]) for j in todo if j[0] == scale)
            keep = Lc + int(math.ceil(12.0 * cfg.data.vol_ema_half_life_days
                                      * bars_per_day(MARKET, scale))) + 8
            print(f"load {scale} keep_bars={keep} codes={len(codes)}", flush=True)
            frames = load_frames(data_root, codes, scale, earliest, keep)
            loaded_scale = scale
        seed = args.seed + 10007 * (SCALES.index(scale) + 1) + ai
        t1 = time.time()
        row = run_anchor(model, frames, instruments, codes, scale, anchor, Lc, Lh, stats, cfg,
                         tdays, args.val_hi, K, S, args.chunk, seed, device)
        if row is None:
            print(f"[{ji}/{len(jobs)}] {scale} {anchor} no valid samples, skipped", flush=True)
            continue
        save_npz(path, row)
        done += 1
        avg = (time.time() - t_run) / done
        print(f"[{ji}/{len(jobs)}] {scale} {anchor} n={len(row['inst'])} "
              f"{time.time() - t1:.1f}s  ran {done}/{len(todo)} "
              f"ETA {fmt_dur(avg * (len(todo) - done))}", flush=True)

    print(f"\nInference done, results in {args.out / 'raw'}, took {fmt_dur(time.time() - t0)}")
    print(f"Next: python eval/cal_metrics.py --results {args.out}")


if __name__ == "__main__":
    main()

```

---

### `eval/infer_for_pred.py`

```python
#!/usr/bin/env python
"""KiT inference for a chosen stock, time scale and anchor time; predicts the following K-lines and plots them.

A case is one stock x one scale x one anchor time. The model sees the last Lc bars up to and
including the anchor and predicts the next Lh bars. Lc/Lh per scale (from the checkpoint):

  1m 1200/120   5m 960/96   15m 800/64   30m 640/40   1h 400/20   2h 360/20   1d 250/20

Usage (no arguments runs the 7 built-in cases):
  python eval/infer_for_pred.py
  python eval/infer_for_pred.py --case 601899.SH,5m,2026-03-04 --case 000001.SZ,1d,2026-02-27
  python eval/infer_for_pred.py --case 300750.SZ,30m,"2026-03-10 11:30" --paths 64 --steps 16
  python eval/infer_for_pred.py --no-plot

--case is code,scale,anchor and can be repeated. A date-only anchor means that day's close;
with a time it means the last bar at or before that time.

Errors out if:
  - the code is not in instruments.json or has no data file for the scale
  - fewer than Lc bars exist before the anchor
  - fewer than Lh real bars exist after the anchor
  - --ctx-len / --pred-len differ from the model window for that scale

Other settings match infer_for_eval.py (K=16 paths, 32 Euler steps, bf16, no CFG) and can be changed.
Output in results/infer_for_pred/: one PNG and one npz per case, plus summary.csv and infer_meta.json.
"""
from __future__ import annotations

import os

# avoid duplicate libiomp abort on Windows
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))  # make kit_v1 importable


def _rel(p: Path) -> str:
    """Path relative to the repo root."""
    p = Path(p).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.name
SCALES = ("1m", "5m", "15m", "30m", "1h", "2h", "1d")
MARKET = "ashare"

# default cases: one per scale
DEFAULT_CASES = [
    "600681.SH,1m,2026-02-04",
    "300591.SZ,5m,2026-01-23",
    "600989.SH,15m,2026-02-06",
    "300260.SZ,30m,2026-01-26",
    "300733.SZ,1h,2026-02-09",
    "603590.SH,2h,2026-01-19",
    "300368.SZ,1d,2026-01-05",
]


def parse_case(text: str) -> tuple[str, str, pd.Timestamp, bool]:
    """'code,scale,anchor' -> (code, scale, anchor cutoff time, whether only a date was given)."""
    parts = [p.strip() for p in text.split(",", 2)]
    if len(parts) != 3 or not all(parts):
        raise SystemExit(f"--case format must be code,scale,anchor; got {text!r}")
    code, scale, when = parts
    if scale not in SCALES:
        raise SystemExit(f"--case {text!r}: unknown scale {scale!r}; choices: {SCALES}")
    try:
        ts = pd.Timestamp(when)
    except Exception:
        raise SystemExit(f"--case {text!r}: cannot parse anchor time {when!r}")
    date_only = ts == ts.normalize() and len(when.strip()) <= 10
    end = ts + pd.Timedelta(hours=23, minutes=59, seconds=59) if date_only else ts
    return code, scale, end, date_only


def parse_len_table(text: str, what: str) -> dict[str, int]:
    """'1m:1200,5m:960' -> {scale: length}; empty string -> {}."""
    out = {}
    for item in filter(None, (x.strip() for x in text.split(","))):
        try:
            k, v = item.split(":")
            out[k.strip()] = int(v)
        except ValueError:
            raise SystemExit(f"{what} format must be scale:length[,scale:length]; got {text!r}")
        if k.strip() not in SCALES:
            raise SystemExit(f"{what}: unknown scale {k.strip()!r}; choices: {SCALES}")
    return out


def load_case_frame(data_root: Path, code: str, scale: str, end: pd.Timestamp,
                    Lc: int, Lh: int, keep: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load parquet and check range; return (history up to the anchor incl. EMA warmup, Lh real bars after it)."""
    path = data_root / MARKET / scale / f"{code}.parquet"
    if not path.is_file():
        raise SystemExit(f"{code} has no {scale} data: {path}")
    df = pd.read_parquet(path, columns=["datetime", "open", "high", "low", "close", "volume"])
    ts = pd.DatetimeIndex(df["datetime"])
    first, last = ts[0], ts[-1]
    rng = f"local {code} {scale} data range {first} .. {last}"
    if end < first:
        raise SystemExit(f"anchor {end} is earlier than the data start. {rng}")
    n_hist = int(ts.searchsorted(end, side="right"))
    if n_hist < Lc:
        raise SystemExit(
            f"{code} {scale} anchor {end} has only {n_hist} bars before it, the model needs {Lc} bars of history (padding not allowed). "
            f"Move the anchor later. {rng}")
    n_fut = len(ts) - n_hist
    if n_fut < Lh:
        raise SystemExit(
            f"{code} {scale} anchor {end} has only {n_fut} real bars after it, the prediction window needs {Lh}, beyond the end of local data. "
            f"Move the anchor earlier. {rng}")
    hist = df.iloc[max(0, n_hist - keep):n_hist].reset_index(drop=True)
    fut = df.iloc[n_hist:n_hist + Lh].reset_index(drop=True)
    return hist, fut


def draw_candles(ax, xs, o, h, l, c, width=0.34, up="#d43a3a", dn="#2f9e5e",
                 alpha=1.0, lw=0.8, zorder=3):
    """Draw candles (red up / green down by default; caller overrides colors)."""
    from matplotlib.patches import Rectangle
    for xi, oi, hi, li, ci in zip(xs, o, h, l, c):
        color = up if ci >= oi else dn
        ax.plot([xi, xi], [li, hi], color=color, lw=lw, alpha=alpha, zorder=zorder,
                solid_capstyle="butt", snap=False)
        span = max(abs(ci - oi), (hi - li) * 1e-3 + 1e-12)   # keep doji visible
        ax.add_patch(Rectangle((xi - width / 2, min(oi, ci)), width, span, facecolor=color,
                               edgecolor=color, lw=0.4, alpha=alpha, zorder=zorder, snap=False))


def plot_case(ax_p, ax_v, res: dict, ctx_show: int) -> None:
    """Price panel + volume panel. Gray=recent history, red/green=actual future, blue/purple=representative predicted path, blue band=predicted close quantiles."""
    ctx = res["ctx_tail"].tail(ctx_show)
    fut, pred = res["fut"], res["pred"]
    n_ctx, n_fut = len(ctx), len(fut)
    x_ctx = np.arange(n_ctx)
    x_fut = np.arange(n_ctx, n_ctx + n_fut)
    k = res["k_rep"]

    q05, q25, q50, q75, q95 = np.quantile(pred["close"], [.05, .25, .5, .75, .95], axis=0)
    draw_candles(ax_p, x_ctx, ctx["open"], ctx["high"], ctx["low"], ctx["close"],
                 up="#8a8a8a", dn="#b9b9b9", alpha=0.9)
    ax_p.fill_between(x_fut, q05, q95, color="#1f77b4", alpha=0.10, zorder=1, label="pred close q05-q95")
    ax_p.fill_between(x_fut, q25, q75, color="#1f77b4", alpha=0.18, zorder=1, label="pred close q25-q75")
    ax_p.plot(x_fut, q50, color="#1f77b4", lw=1.0, ls="--", alpha=0.8, zorder=2, label="pred close median")
    draw_candles(ax_p, x_fut - 0.21, fut["open"], fut["high"], fut["low"], fut["close"])
    draw_candles(ax_p, x_fut + 0.21, pred["open"][k], pred["high"][k], pred["low"][k], pred["close"][k],
                 up="#2b6cb0", dn="#9f5fd4", alpha=0.95)
    ax_p.axvline(n_ctx - 0.5, color="k", ls=":", lw=1.0)
    ax_p.set_xlim(-1, n_ctx + n_fut)
    ax_p.set_title(f"{res['code']} {res['scale']}  anchor={res['anchor']}   "
                   f"actual {res['act_ret']:+.2%} / pred median {res['pred_ret_med']:+.2%} "
                   f"(actual @ p{res['act_pct']:.0f})", fontsize=10)
    ax_p.grid(alpha=0.25)
    ax_p.tick_params(labelbottom=False)
    ax_p.legend(loc="upper left", fontsize=8, framealpha=0.9)

    ax_v.bar(x_ctx, ctx["volume"], width=0.6, color="#bdbdbd", alpha=0.8)
    ax_v.bar(x_fut - 0.21, fut["volume"], width=0.38, color="#d43a3a", alpha=0.85, label="actual vol")
    ax_v.bar(x_fut + 0.21, pred["volume"][k], width=0.38, color="#2b6cb0", alpha=0.85,
             label="pred vol (representative path)")
    ax_v.axvline(n_ctx - 0.5, color="k", ls=":", lw=1.0)
    ax_v.set_xlim(-1, n_ctx + n_fut)
    ax_v.grid(alpha=0.25)
    ax_v.set_yticks([])
    ax_v.legend(loc="upper left", fontsize=8, framealpha=0.9, ncol=2)

    all_ts = list(ctx["datetime"]) + list(fut["datetime"])
    ticks = np.linspace(0, len(all_ts) - 1, 6).astype(int)
    fmt = "%Y-%m-%d" if res["scale"] == "1d" else "%m-%d %H:%M"
    ax_v.set_xticks(ticks)
    ax_v.set_xticklabels([pd.Timestamp(all_ts[i]).strftime(fmt) for i in ticks], fontsize=8, rotation=20)


def setup_font() -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["axes.unicode_minus"] = False


def render(results: list[dict], out_dir: Path, ctx_show: int, suptitle: str) -> None:
    import matplotlib.pyplot as plt
    for r in results:
        fig = plt.figure(figsize=(11, 6.5))
        inner = fig.add_gridspec(2, 1, height_ratios=[3, 1], hspace=0.06)
        ax_p = fig.add_subplot(inner[0])
        ax_v = fig.add_subplot(inner[1], sharex=ax_p)
        plot_case(ax_p, ax_v, r, ctx_show)
        fig.suptitle(suptitle, fontsize=9, y=0.995)
        fig.savefig(r["png"], dpi=140, bbox_inches="tight")
        plt.close(fig)


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    ap = argparse.ArgumentParser(
        description="KiT inference: predict the K-line segment after a given instrument/scale/time point and plot it",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="--case format: code,scale,anchor  e.g. --case 601899.SH,5m,2026-03-04  "
               "--case 300750.SZ,30m,\"2026-03-10 11:30\" (repeatable; if omitted, the seven built-in cases are run)")
    ap.add_argument("--case", action="append", default=None, metavar="code,scale,anchor",
                    help="position to predict, repeatable. anchor = end of the history window; a date alone means that day's close")
    ap.add_argument("--data-root", type=Path, default=ROOT / "data")
    ap.add_argument("--ckpt", type=Path, default=ROOT / "ckpt" / "step_market_284M.pt")
    ap.add_argument("--out", type=Path, default=ROOT / "results" / "infer_for_pred")
    ap.add_argument("--plot", action=argparse.BooleanOptionalAction, default=True,
                    help="whether to plot (default on, --no-plot disables; matplotlib not needed then)")
    ap.add_argument("--ctx-show", type=int, default=60, help="number of trailing history bars shown in the plot")
    ap.add_argument("--ctx-len", default="",
                    help="for validation: scale:Lc,... Must equal the model window, otherwise an error is raised (the model supports only its training windows)")
    ap.add_argument("--pred-len", default="", help="for validation: scale:Lh,... Same as above")
    ap.add_argument("--paths", type=int, default=16, help="number of sampled paths K per case (same as infer_for_eval)")
    ap.add_argument("--steps", type=int, default=32, help="number of integration steps (same as infer_for_eval)")
    ap.add_argument("--solver", choices=("euler", "heun"), default="euler")
    ap.add_argument("--cfg-w", type=float, default=1.0, help="identity CFG weight, 1.0=off (hurts calibration, use with care)")
    ap.add_argument("--hist-cfg-w", type=float, default=1.0, help="history CFG weight, 1.0=off")
    ap.add_argument("--precision", choices=("fp32", "bf16", "fp16"), default=None,
                    help="forward precision, default bf16 on CUDA (same as infer_for_eval), fp32 on CPU")
    ap.add_argument("--chunk", type=int, default=0, help="forward batch chunk size (sequences), 0=auto by GPU memory")
    ap.add_argument("--seed", type=int, default=0, help="random seed; case i uses seed+i")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    args = ap.parse_args()

    cases = [parse_case(c) for c in (args.case or DEFAULT_CASES)]
    ctx_req = parse_len_table(args.ctx_len, "--ctx-len")
    pred_req = parse_len_table(args.pred_len, "--pred-len")

    from kit_v1.data.calendar import bars_per_day, load_trading_days
    from kit_v1.data.normalize import load_stats
    from kit_v1.infer import (denormalize_paths, flow_sample, load_model_and_config,
                                 paths_to_ohlcv, prepare_inference_window)

    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise SystemExit("CUDA requested, but torch.cuda.is_available() is False")
    precision = args.precision or ("bf16" if device.type == "cuda" else "fp32")
    if args.chunk <= 0:
        gb = torch.cuda.get_device_properties(device).total_memory / 2**30 if device.type == "cuda" else 0
        args.chunk = 256 if gb >= 70 else 128 if gb >= 38 else 48 if gb >= 15 else 16

    data_root = args.data_root
    instruments = json.loads((data_root / "instruments.json").read_text(encoding="utf-8"))
    stats = load_stats(data_root / "stats.json")
    tdays = load_trading_days(data_root / "trade_dates.csv")
    if tdays is None:
        raise SystemExit(f"missing trading-day table: {data_root / 'trade_dates.csv'}")

    model, cfg = load_model_and_config(str(args.ckpt), "tiny", args.seed)

    # validate all cases before loading weights
    plans = []
    for code_, scale, end, date_only in cases:
        if code_ not in instruments:
            raise SystemExit(f"{code_} is not in {data_root / 'instruments.json'} (must be one of the {len(instruments)} stocks with local data)")
        Lc, Lh = cfg.data.window_for(scale)
        if scale in ctx_req and ctx_req[scale] != Lc:
            raise SystemExit(f"--ctx-len {scale}:{ctx_req[scale]} does not match the model: the {scale} history window must be {Lc} bars")
        if scale in pred_req and pred_req[scale] != Lh:
            raise SystemExit(f"--pred-len {scale}:{pred_req[scale]} does not match the model: the {scale} prediction window must be {Lh} bars")
        keep = Lc + int(math.ceil(12.0 * cfg.data.vol_ema_half_life_days * bars_per_day(MARKET, scale))) + 8
        hist, fut = load_case_frame(data_root, code_, scale, end, Lc, Lh, keep)
        plans.append((code_, scale, end, Lc, Lh, hist, fut))

    model.to(device).eval()
    args.out.mkdir(parents=True, exist_ok=True)
    print(f"device={device} precision={precision} K={args.paths} steps={args.steps} solver={args.solver} "
          f"cfg_w={args.cfg_w} hist_cfg_w={args.hist_cfg_w} ckpt={args.ckpt.name}", flush=True)

    results, rows = [], []
    for i, (code_, scale, end, Lc, Lh, hist, fut) in enumerate(plans):
        t1 = time.time()
        inst = instruments[code_]
        win = prepare_inference_window(
            hist, MARKET, scale, Lc=Lc, Lh=Lh, stats=stats, soft_clip_c=cfg.data.soft_clip_c,
            half_life_days=cfg.data.vol_ema_half_life_days, end_ts=end,
            sector_id=int(inst.get("sector", 0)), inst_id=int(inst.get("vocab_index", 0)),
            trading_days=tdays)
        if win["n_pad"] != 0:
            raise SystemExit(f"{code_} {scale}: valid history {Lc - win['n_pad']} bars < {Lc}, padding not allowed")
        # future timestamps must match the actual following bars
        if not pd.DatetimeIndex(fut["datetime"]).equals(pd.DatetimeIndex(win["future_timestamps"])):
            raise SystemExit(
                f"{code_} {scale} anchor {end}: timestamps of the real following bars differ from the calendar projection (possible suspension/missing bars in the range); "
                "this window is unsuitable for prediction, choose another anchor")
        paths = flow_sample(
            model, win["x_ctx"], win["cond"], Lh=Lh, steps=args.steps, solver=args.solver,
            n_paths=args.paths, cfg_w=args.cfg_w, hist_cfg_w=args.hist_cfg_w,
            generator=torch.Generator().manual_seed(args.seed + i), device=device,
            chunk_size=args.chunk, precision=precision)
        feats = denormalize_paths(paths, MARKET, scale, stats, c=cfg.data.soft_clip_c)[0]   # [K,Lh,5]
        pred = paths_to_ohlcv(feats, win["prev_close"], win["prev_ema"], win["half_life_bars"])
        pred = {k: np.asarray(v) for k, v in pred.items()}

        prev_close = win["prev_close"]
        term = np.log(pred["close"][:, -1] / prev_close)                 # [K] terminal cumulative return
        act_ret = float(np.log(fut["close"].iloc[-1] / prev_close))
        k_rep = int(np.argsort(term)[len(term) // 2])                    # representative path = median terminal return
        pred_cum = np.log(pred["close"] / prev_close)                    # [K,Lh]
        act_cum = np.log(fut["close"].to_numpy(dtype=np.float64) / prev_close)
        med_cum = pred_cum.mean(0)
        curve_corr = float(np.corrcoef(act_cum, med_cum)[0, 1]) if act_cum.std() > 0 and med_cum.std() > 0 else float("nan")
        tag = f"{code_}_{scale}_{end.strftime('%Y%m%d')}" + ("" if end.hour == 23 else end.strftime("_%H%M"))
        res = dict(code=code_, scale=scale, anchor=str(win["ctx_timestamps"][-1]), Lc=Lc, Lh=Lh,
                   ctx_tail=hist.tail(max(args.ctx_show, 1)), fut=fut, pred=pred, k_rep=k_rep,
                   act_ret=act_ret, pred_ret_med=float(np.median(term)),
                   act_pct=float((term <= act_ret).mean() * 100), png=args.out / f"{tag}.png")
        results.append(res)
        np.savez_compressed(
            args.out / f"{tag}.npz", pred_feat=np.asarray(feats, dtype=np.float32),
            **{f"pred_{k}": v.astype(np.float32) for k, v in pred.items()},
            act_ohlcv=fut[["open", "high", "low", "close", "volume"]].to_numpy(dtype=np.float32),
            fut_ts=pd.DatetimeIndex(fut["datetime"]).to_numpy(dtype="datetime64[ns]"),
            prev_close=np.float64(prev_close), k_rep=k_rep)
        rows.append(dict(
            code=code_, scale=scale, ctx_start=str(win["ctx_timestamps"][0]), ctx_end=res["anchor"],
            pred_start=str(fut["datetime"].iloc[0]), pred_end=str(fut["datetime"].iloc[-1]), Lc=Lc, Lh=Lh,
            act_ret=act_ret, pred_ret_mean=float(term.mean()), pred_ret_q05=float(np.quantile(term, .05)),
            pred_ret_q50=float(np.median(term)), pred_ret_q95=float(np.quantile(term, .95)),
            act_percentile=res["act_pct"], curve_corr=curve_corr,
            act_in_q05_q95=float(np.mean((act_cum >= np.quantile(pred_cum, .05, axis=0))
                                         & (act_cum <= np.quantile(pred_cum, .95, axis=0)))),
            seconds=round(time.time() - t1, 1)))
        r = rows[-1]
        print(f"[{i + 1}/{len(plans)}] {code_} {scale} history {r['ctx_start']} .. {r['ctx_end']} ({Lc} bars)  "
              f"predicted {r['pred_start']} .. {r['pred_end']} ({Lh} bars)\n"
              f"      terminal return actual {act_ret:+.2%}  predicted median {r['pred_ret_q50']:+.2%} "
              f"[q05 {r['pred_ret_q05']:+.2%}, q95 {r['pred_ret_q95']:+.2%}]  "
              f"cumulative-return curve corr {curve_corr:.3f}  {r['seconds']}s", flush=True)

    pd.DataFrame(rows).to_csv(args.out / "summary.csv", index=False)
    (args.out / "infer_meta.json").write_text(json.dumps({
        "ckpt": _rel(args.ckpt), "data_root": _rel(data_root), "cases": args.case or DEFAULT_CASES,
        "k_paths": args.paths, "steps": args.steps, "solver": args.solver, "precision": precision,
        "cfg_w": args.cfg_w, "hist_cfg_w": args.hist_cfg_w, "seed": args.seed, "device": str(device),
        "device_type": device.type,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.plot:
        setup_font()
        title = (f"{args.ckpt.name} | gray=history tail ({args.ctx_show})  red/green=actual  "
                 f"blue/purple=predicted representative path (median terminal of K={args.paths})  "
                 f"band=pred close quantiles")
        render(results, args.out, args.ctx_show, title)
        print(f"Plots saved to {args.out}")
    print(f"Done, results in {args.out}")


if __name__ == "__main__":
    main()

```

---

### `kit_v1/__init__.py`

```python
"""KiT: K-line Diffusion Transformer."""

__version__ = "0.1.0"

```

---

### `kit_v1/config.py`

```python
"""Config dataclasses (model / data / train / infer), presets, and YAML/JSON I/O.

Does not import torch; pyyaml is imported lazily. The full model presets live
in configs/*.yaml (e.g. --config configs/dit_300m.yaml).
"""
from __future__ import annotations

import dataclasses
import json
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple


# Per-scale tables are compact strings, e.g.
#   data.scale_windows = "1m:1200/120,1d:500/20/125"   # scale:Lc/Lh[/trunc_min]
#   data.scale_strides = "1m:60,1d:10"                  # scale:stride (bars)
# Scales not listed fall back to the global Lc/Lh/trunc_min/stride.

_WIN_SPEC_HELP = ("format 'scale:Lc/Lh[/trunc_min]', multiple items separated by commas, "
                  "e.g. '1m:1200/120,1d:500/20/125'")
_STRIDE_SPEC_HELP = ("format 'scale:stride', multiple items separated by commas, "
                     "e.g. '1m:60,1d:10' (stride <=1 means online random start for that scale)")


def _known_timescales() -> Dict[str, int]:
    from kit_v1.data.calendar import TIMESCALE_IDS
    return TIMESCALE_IDS


def _split_scale_items(spec: str, key: str, help_text: str) -> List[Tuple[str, str]]:
    """Split "scale:value,scale:value" into [(scale, value_str)] and validate names."""
    known = _known_timescales()
    out: List[Tuple[str, str]] = []
    seen: set = set()
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" not in item:
            raise ValueError(f"invalid {key} item (missing ':'): {item!r}; {help_text}")
        scale, _, rest = item.partition(":")
        scale, rest = scale.strip(), rest.strip()
        if scale not in known:
            raise ValueError(
                f"unknown timescale {scale!r} ({key}={spec!r}); "
                f"choose from {sorted(known, key=lambda s: known[s])}")
        if scale in seen:
            raise ValueError(f"{key}: timescale {scale!r} appears more than once ({spec!r})")
        if not rest:
            raise ValueError(f"{key}: scale {scale!r} has no value ({spec!r}); {help_text}")
        seen.add(scale)
        out.append((scale, rest))
    return out


def parse_timescales(spec: str) -> Optional[List[str]]:
    """Parse a timescale whitelist like "1m,30m" into a list; empty string gives None (no filter)."""
    known = _known_timescales()
    out: List[str] = []
    seen: set = set()
    for item in spec.split(","):
        name = item.strip()
        if not name:
            continue
        if name not in known:
            raise ValueError(
                f"data.timescales contains unknown timescale {name!r} (spec={spec!r}); "
                f"choose from {sorted(known, key=lambda s: known[s])}")
        if name in seen:
            raise ValueError(
                f"timescale {name!r} appears more than once in data.timescales ({spec!r})")
        seen.add(name)
        out.append(name)
    return out or None


def _known_markets() -> Dict[str, int]:
    from kit_v1.data.calendar import MARKET_IDS
    return MARKET_IDS


def parse_market_weights(spec: str) -> Optional[Dict[str, float]]:
    """Parse 'ashare:0.5,us:0.3,crypto:0.2' into {market: weight}; empty gives None.

    Weights need not sum to 1 and may cover only some markets.
    """
    spec = (spec or "").strip()
    if not spec:
        return None
    known = _known_markets()
    out: Dict[str, float] = {}
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" not in item:
            raise ValueError(
                f"invalid data.market_weights item (missing ':'): {item!r}; "
                "format 'market:weight,...', e.g. 'ashare:0.5,us:0.3,crypto:0.2'")
        mk, _, rest = item.partition(":")
        mk, rest = mk.strip(), rest.strip()
        if mk not in known:
            raise ValueError(
                f"data.market_weights contains unknown market {mk!r}; choose from {sorted(known)}")
        if mk in out:
            raise ValueError(f"market {mk!r} appears more than once in data.market_weights ({spec!r})")
        try:
            w = float(rest)
        except ValueError:
            raise ValueError(
                f"weight of {mk!r} in data.market_weights is not a number: {rest!r}") from None
        if w < 0:
            raise ValueError(f"weight of {mk!r} in data.market_weights must not be negative, got {w}")
        out[mk] = w
    if out and sum(out.values()) <= 0:
        raise ValueError(f"data.market_weights weights must sum to > 0 ({spec!r})")
    return out or None


def parse_scale_windows(spec: str) -> Dict[str, Tuple[int, int, int]]:
    """Parse the per-scale window table into {scale: (Lc, Lh, trunc_min)}.

    trunc_min is 0 when omitted (see DataConfig.trunc_min_for).
    """
    out: Dict[str, Tuple[int, int, int]] = {}
    for scale, rest in _split_scale_items(spec, "data.scale_windows", _WIN_SPEC_HELP):
        parts = [p.strip() for p in rest.split("/")]
        if len(parts) not in (2, 3):
            raise ValueError(
                f"data.scale_windows: scale {scale!r} has value {rest!r}, should be "
                f"'Lc/Lh' or 'Lc/Lh/trunc_min'; {_WIN_SPEC_HELP}")
        vals: List[int] = []
        for raw, name in zip(parts, ("Lc", "Lh", "trunc_min")):
            try:
                val = int(raw)
            except ValueError:
                raise ValueError(
                    f"data.scale_windows {scale}.{name} is not an integer: {raw!r}") from None
            if val <= 0:
                raise ValueError(
                    f"data.scale_windows {scale}.{name} must be a positive integer, got {val}")
            vals.append(val)
        Lc, Lh = vals[0], vals[1]
        trunc_min = vals[2] if len(vals) == 3 else 0
        if trunc_min > Lc:
            raise ValueError(
                f"data.scale_windows {scale}.trunc_min({trunc_min}) "
                f"must not exceed Lc({Lc})")
        out[scale] = (Lc, Lh, trunc_min)
    return out


def parse_scale_strides(spec: str) -> Dict[str, int]:
    """Parse the per-scale stride table into {scale: stride}."""
    out: Dict[str, int] = {}
    for scale, rest in _split_scale_items(spec, "data.scale_strides",
                                          _STRIDE_SPEC_HELP):
        try:
            val = int(rest)
        except ValueError:
            raise ValueError(
                f"stride of {scale} in data.scale_strides is not an integer: {rest!r}") from None
        if val < 0:
            raise ValueError(
                f"stride of {scale} in data.scale_strides must not be negative, got {val}")
        out[scale] = val
    return out


# Suggested per-scale windows and strides (Lc/Lh/trunc_min and start stride in bars).
# DataConfig defaults to empty strings, i.e. one global window for all scales.
DEFAULT_SCALE_WINDOWS: str = (
    "1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,"
    "1h:400/20/100,2h:360/20/90,1d:250/20/64"
)
DEFAULT_SCALE_STRIDES: str = "1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10"


@dataclass
class ModelConfig:
    """Model architecture settings."""
    d_model: int = 2048
    n_layers: int = 20
    n_heads: int = 16
    ffn_hidden: int = 5632          # SwiGLU hidden size
    in_features: int = 5            # diffusion state dimension
    rope_theta: float = 10000.0
    n_registers: int = 4            # register tokens
    inst_vocab: int = 32768         # instrument embedding slots
    inst_dim: int = 512             # low-rank instrument embedding dim
    market_slots: int = 16
    sector_slots: int = 64
    scale_slots: int = 16           # timescale embedding slots
    t_emb_dim: int = 256            # timestep sinusoidal dim
    clock_dim: int = 16             # clock-time Fourier dim
    sess_hidden: int = 256          # in-session position MLP hidden size
    yday_dim: int = 8               # day-of-year Fourier dim (sin/cos for k=1..4)
    qk_norm: bool = True
    attn_backend: str = "auto"      # auto | flash2 | sdpa | math
    use_activation_checkpointing: bool = False


@dataclass
class DataConfig:
    """Data pipeline settings."""
    data_root: str = ""
    stats_path: str = ""
    Lc: int = 1024                  # default history length
    Lh: int = 128                   # default horizon length
    trunc_prob: float = 0.3         # probability of random history truncation
    trunc_min: int = 256            # default minimum truncated length
    # Timescale whitelist, e.g. "30m" or "1m,30m". Empty = all scales in the data tree.
    timescales: str = ""
    # Timescale whitelist for validation only. Empty = same as timescales.
    val_timescales: str = ""
    scale_windows: str = ""         # "scale:Lc/Lh[/trunc_min],..."
    stride: int = 0                 # global start stride; <=1 = online random start
    scale_strides: str = ""         # "scale:stride,..."
    stride_jitter: float = 0.5      # stride jitter ratio +-round(stride*jitter), only if stride>1
    soft_clip_c: float = 6.0        # soft clip c*tanh(x/c)
    vol_ema_half_life_days: float = 5.0  # volume-ratio EMA half-life
    temperature_tau: float = 0.5    # bucket sampling temperature; 1.0 = epoch traversal mode
    per_inst_cap: int = 0           # max samples per instrument, 0 = unlimited
    # Market sampling weights, e.g. 'ashare:0.5,us:0.3,crypto:0.2'. Empty = by bar count^tau.
    market_weights: str = ""
    train_end: str = "2023-12-31"
    val_start: str = "2024-01-01"
    val_end: str = "2024-06-30"
    test_start: str = "2024-07-01"
    synthetic: bool = False
    cache_max_inst: int = 256      # LRU capacity of the instrument cache, 0 = unlimited
    # If >0, only rows from (start - this * half-life) are processed per window
    # instead of the whole series. <=0 processes the full series.
    ema_warmup_halflives: float = 12.0
    raw_1m_root: str = ""           # raw 1m root; if set, aggregate to multi-scale tree before training
    agg_timescales: str = "1m,5m,15m,30m,1h,2h,1d"  # target scales, comma separated
    agg_workers: int = 8            # aggregation workers

    def timescales_list(self) -> Optional[List[str]]:
        """Timescale whitelist, or None for all scales."""
        return parse_timescales(self.timescales)

    def market_weights_map(self) -> Optional[Dict[str, float]]:
        """Parsed market weights, or None."""
        return parse_market_weights(self.market_weights)

    def val_timescales_list(self) -> Optional[List[str]]:
        """Validation timescale whitelist; falls back to timescales."""
        return parse_timescales(self.val_timescales) or self.timescales_list()

    def windows_map(self) -> Dict[str, Tuple[int, int, int]]:
        """Parsed {scale: (Lc, Lh, trunc_min or 0)}."""
        return parse_scale_windows(self.scale_windows)

    def strides_map(self) -> Dict[str, int]:
        """Parsed {scale: stride}."""
        return parse_scale_strides(self.scale_strides)

    def window_for(self, timescale: str) -> Tuple[int, int]:
        """(Lc, Lh) for a scale, falling back to the global values."""
        entry = self.windows_map().get(timescale)
        return (entry[0], entry[1]) if entry is not None else (self.Lc, self.Lh)

    def trunc_min_for(self, timescale: str) -> int:
        """Minimum truncated length for a scale: the table value, else min(trunc_min, Lc)."""
        entry = self.windows_map().get(timescale)
        if entry is not None and entry[2] > 0:
            return entry[2]
        Lc = entry[0] if entry is not None else self.Lc
        return min(self.trunc_min, Lc)

    def stride_for(self, timescale: str) -> int:
        """Start stride for a scale, falling back to the global stride."""
        val = self.strides_map().get(timescale)
        return int(self.stride if val is None else val)

    def max_seq_len(self) -> int:
        """Longest Lc+Lh over the selected scales."""
        selected = self.timescales_list()
        if selected is not None:
            return max(sum(self.window_for(ts)) for ts in selected)
        cands = [self.Lc + self.Lh]
        cands += [Lc + Lh for Lc, Lh, _ in self.windows_map().values()]
        return max(cands)


@dataclass
class TrainConfig:
    """Training settings."""
    global_batch: int = 1024
    micro_batch: int = 8
    lr: float = 2e-4
    warmup_steps: int = 2000
    total_steps: int = 400000
    decay_frac: float = 0.2         # fraction of steps for the final decay
    min_lr: float = 1e-5
    lr_drop_step: int = 0           # >0: two-stage lr; from this step lr is multiplied by lr_drop_ratio
    lr_drop_ratio: float = 0.1
    beta1: float = 0.9
    beta2: float = 0.95
    eps: float = 1e-15
    weight_decay: float = 0.1
    grad_clip: float = 1.0
    ema_decay: float = 0.9999
    precision: str = "bf16"         # fp32 | fp16 | bf16
    parallel: str = "fsdp"          # none | ddp | fsdp
    fsdp_sharding: str = "grad_op"  # grad_op | full
    inst_dropout: float = 0.1       # instrument embedding dropout
    allcond_dropout: float = 0.05   # drop all conditions
    hist_dropout: float = 0.1       # drop the whole history
    compile: bool = False
    seed: int = 42
    log_every: int = 10
    val_every: int = 1000
    val_batches: int = 8            # validation micro-batches; use >= number of scales
    ckpt_every: int = 1000
    out_dir: str = "runs/default"
    resume: str = ""


@dataclass
class InferConfig:
    """Inference settings."""
    steps: int = 32
    solver: str = "euler"           # euler | heun
    n_paths: int = 64
    cfg_w: float = 1.0              # CFG weight, 1.0 = off
    hist_cfg_w: float = 1.0         # history-CFG weight, 1.0 = off


@dataclass
class Config:
    """Top-level config: model / data / train / infer."""
    model: ModelConfig = field(default_factory=ModelConfig)
    data: DataConfig = field(default_factory=DataConfig)
    train: TrainConfig = field(default_factory=TrainConfig)
    infer: InferConfig = field(default_factory=InferConfig)

    def to_dict(self) -> Dict[str, Any]:
        return dataclasses.asdict(self)

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Config":
        return cls(
            model=ModelConfig(**d.get("model", {})),
            data=DataConfig(**d.get("data", {})),
            train=TrainConfig(**d.get("train", {})),
            infer=InferConfig(**d.get("infer", {})),
        )

    def save_json(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)

    @classmethod
    def load_json(cls, path: str) -> "Config":
        with open(path, "r", encoding="utf-8") as f:
            return cls.from_dict(json.load(f))

    def save_yaml(self, path: str) -> None:
        """Write all four sections to YAML."""
        import yaml
        with open(path, "w", encoding="utf-8") as f:
            yaml.safe_dump(self.to_dict(), f, sort_keys=False,
                           allow_unicode=True, default_flow_style=False)

    @classmethod
    def load_yaml(cls, path: str, base: "Config | None" = None) -> "Config":
        """Load a (possibly partial) YAML file on top of base (default Config()).

        Unknown sections or keys raise ValueError; values are converted to the field types.
        """
        import yaml
        with open(path, "r", encoding="utf-8") as f:
            raw = yaml.safe_load(f)
        if raw is None:
            raw = {}
        if not isinstance(raw, dict):
            raise ValueError(f"YAML top level must be a mapping (file {path}), got {type(raw).__name__}")
        cfg = cls.from_dict((base if base is not None else cls()).to_dict())
        for sec_name, sec_raw in raw.items():
            if sec_name not in ("model", "data", "train", "infer"):
                raise ValueError(f"unknown config section: {sec_name!r} (file {path})")
            if sec_raw is None:
                continue
            if not isinstance(sec_raw, dict):
                raise ValueError(
                    f"config section {sec_name!r} must be a mapping (file {path}), "
                    f"got {type(sec_raw).__name__}")
            section = getattr(cfg, sec_name)
            names = {f.name for f in dataclasses.fields(section)}
            for field_name, value in sec_raw.items():
                key = f"{sec_name}.{field_name}"
                if field_name not in names:
                    raise ValueError(f"unknown config key: {key!r} (file {path})")
                cur = getattr(section, field_name)
                setattr(section, field_name, _coerce(value, type(cur), key))
        cfg.validate()
        return cfg

    def apply_overrides(self, overrides: List[str]) -> "Config":
        """Apply "section.key=value" overrides, converting to the field type."""
        for item in overrides:
            if "=" not in item:
                raise ValueError(f"invalid override item (missing '='): {item!r}")
            key, _, raw = item.partition("=")
            key = key.strip()
            if "." not in key:
                raise ValueError(f"invalid override key (expected section.field): {key!r}")
            sec_name, _, field_name = key.partition(".")
            if sec_name not in ("model", "data", "train", "infer"):
                raise ValueError(f"unknown config section: {sec_name!r} (from {item!r})")
            section = getattr(self, sec_name)
            fields = {f.name: f for f in dataclasses.fields(section)}
            if field_name not in fields:
                raise ValueError(f"unknown config key: {key!r}")
            target_type = fields[field_name].type
            cur = getattr(section, field_name)
            setattr(section, field_name, _convert(raw.strip(), type(cur), key))
            del target_type
        self.validate()
        return self

    def validate(self) -> "Config":
        """Check values and cross-field constraints; raises ValueError."""
        parse_scale_windows(self.data.scale_windows)
        parse_scale_strides(self.data.scale_strides)
        parse_timescales(self.data.timescales)
        parse_timescales(self.data.val_timescales)
        parse_market_weights(self.data.market_weights)
        if self.data.stride < 0:
            raise ValueError(f"data.stride must not be negative, got {self.data.stride}")
        if self.data.stride_jitter < 0:
            raise ValueError(
                f"data.stride_jitter must not be negative, got {self.data.stride_jitter}")
        if not (0 < self.data.trunc_min <= self.data.Lc):
            raise ValueError(
                f"requires 0 < data.trunc_min({self.data.trunc_min}) "
                f"<= data.Lc({self.data.Lc})")
        if self.train.val_batches < 1:
            raise ValueError(
                f"train.val_batches must be at least 1, got {self.train.val_batches}")
        return self


def _convert(raw: str, ty: type, key: str) -> Any:
    """Convert a string to the target type."""
    if ty is bool:
        low = raw.lower()
        if low in ("true", "1", "yes", "on"):
            return True
        if low in ("false", "0", "no", "off"):
            return False
        raise ValueError(f"cannot parse {raw!r} as bool (key {key!r})")
    if ty is int:
        val = float(raw)
        if val != int(val):
            raise ValueError(f"cannot parse {raw!r} as int (key {key!r})")
        return int(val)
    if ty is float:
        return float(raw)
    if ty is str:
        return raw
    raise ValueError(f"unsupported field type {ty} (key {key!r})")


def _coerce(val: Any, ty: type, key: str) -> Any:
    """Validate/convert a YAML scalar to the target type."""
    if isinstance(val, str):
        return _convert(val.strip(), ty, key)
    if ty is bool:
        if isinstance(val, bool):
            return val
        raise ValueError(f"cannot parse {val!r} as bool (key {key!r})")
    if ty is int:
        if isinstance(val, bool):
            raise ValueError(f"cannot use bool {val!r} as int (key {key!r})")
        if isinstance(val, int):
            return val
        if isinstance(val, float) and val == int(val):
            return int(val)
        raise ValueError(f"cannot parse {val!r} as int (key {key!r})")
    if ty is float:
        if isinstance(val, bool):
            raise ValueError(f"cannot use bool {val!r} as float (key {key!r})")
        if isinstance(val, (int, float)):
            return float(val)
        raise ValueError(f"cannot parse {val!r} as float (key {key!r})")
    if ty is str:
        import datetime
        # bare YAML dates are parsed as date objects
        if isinstance(val, (datetime.date, datetime.datetime)):
            return str(val)
        raise ValueError(f"cannot parse {val!r} as str (key {key!r})")
    raise ValueError(f"unsupported field type {ty} (key {key!r})")


def get_config(preset: str = "tiny") -> Config:
    """Return a preset config. Only "tiny" (small CPU smoke-test size) exists.

    For the full model sizes load configs/dit_*.yaml with Config.load_yaml.
    """
    if preset == "tiny":
        cfg = Config()
        cfg.model = ModelConfig(
            d_model=128, n_layers=2, n_heads=4, ffn_hidden=384,
            inst_vocab=128, inst_dim=32, t_emb_dim=64, sess_hidden=64,
            attn_backend="sdpa",
        )
        cfg.data.Lc = 64
        cfg.data.Lh = 16
        cfg.data.trunc_min = 16
        cfg.train.global_batch = 8
        cfg.train.micro_batch = 8
        cfg.train.precision = "fp32"
        cfg.train.parallel = "none"
        cfg.train.warmup_steps = 10
        cfg.train.total_steps = 50
        cfg.train.log_every = 1
        cfg.train.val_every = 0
        cfg.train.val_batches = 4
        cfg.train.ckpt_every = 25
        cfg.train.out_dir = "runs/tiny"
        cfg.infer.steps = 8
        cfg.infer.n_paths = 8
        return cfg
    raise ValueError(
        f"unknown preset: {preset!r} (only the 'tiny' smoke preset is supported; for the three family sizes dit_30m / "
        "dit_100m / dit_300m use --config configs/<name>.yaml, see README)")

```

---

### `kit_v1/data/__init__.py`

```python
"""Data pipeline: candle features, normalization, and calendar utilities.

- features:  candle features (r_gap/r_body/r_up/r_dn/v) and their inverse
- normalize: per-bucket robust (MAD) scaling with tanh soft clipping
- calendar:  trading calendar, per-bar calendar features, event tagging
"""

from kit_v1.data.features import FEATURE_NAMES, compute_features, invert_features
from kit_v1.data.normalize import (
    fit_mad_scale,
    fit_stats,
    load_stats,
    normalize,
    denormalize,
    save_stats,
)
from kit_v1.data.calendar import (
    MARKET_IDS,
    SESSION_TEMPLATES,
    TIMESCALE_IDS,
    TIMESCALE_MINUTES,
    attach_window_calendar,
    bars_per_day,
    bars_per_session,
    detect_events,
    gen_calendar,
    gen_future_timestamps,
)

__all__ = [
    "FEATURE_NAMES",
    "compute_features",
    "invert_features",
    "fit_mad_scale",
    "fit_stats",
    "save_stats",
    "load_stats",
    "normalize",
    "denormalize",
    "MARKET_IDS",
    "TIMESCALE_IDS",
    "TIMESCALE_MINUTES",
    "SESSION_TEMPLATES",
    "bars_per_day",
    "bars_per_session",
    "gen_calendar",
    "gen_future_timestamps",
    "detect_events",
    "attach_window_calendar",
]

```

---

### `kit_v1/data/calendar.py`

```python
"""Trading calendar, per-bar calendar features, and event tagging.

Conventions:
- Slot 0 of every ID table is reserved for [UNK]/[NULL].
- An intraday bar's datetime is its close time and lies on the grid implied by
  SESSION_TEMPLATES; a 1d bar's datetime is the market close of that day.
- For 24/7 markets (e.g. crypto) a bar closing at 00:00 belongs to the previous
  calendar day: dow/month/yday use ts - 1ns, while clock uses the real close time.
- An optional trading_days table (ascending datetime64[D], see load_trading_days)
  makes holidays count as closed days like weekends. Without it, or beyond its
  last date, only Saturdays and Sundays are skipped.
"""

from __future__ import annotations

import warnings
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple, Union

import numpy as np
import pandas as pd

TimestampLike = Union[str, pd.Timestamp, np.datetime64]
TradingDays = Optional[np.ndarray]   # ascending datetime64[D]; None = skip weekends only

# ID tables (slot 0 reserved for [UNK]/[NULL])
MARKET_IDS: Dict[str, int] = {"ashare": 1, "hk": 2, "us": 3, "futures": 4, "crypto": 5}
TIMESCALE_IDS: Dict[str, int] = {
    "1m": 1, "5m": 2, "15m": 3, "30m": 4, "1h": 5, "2h": 6, "1d": 7,
}
TIMESCALE_MINUTES: Dict[str, int] = {
    "1m": 1, "5m": 5, "15m": 15, "30m": 30, "1h": 60, "2h": 120, "1d": 1440,
}

# Scales with exactly one bar per trading day, stamped at the market close.
DAILY_SINGLE_BAR_SCALES: Tuple[str, ...] = ("1d",)

# Trading sessions per market as (open_min, close_min), local minutes of the day.
SESSION_TEMPLATES: Dict[str, List[Tuple[int, int]]] = {
    "ashare": [(570, 690), (780, 900)],   # 9:30-11:30, 13:00-15:00
    "hk": [(570, 720), (780, 960)],       # 9:30-12:00, 13:00-16:00
    "us": [(570, 960)],                   # 9:30-16:00
    "futures": [(540, 900)],              # 9:00-15:00
    "crypto": [(0, 1440)],                # 24/7
}


def _session_close_minutes(s: int, e: int, step: int) -> List[int]:
    """Close minutes of the bars in session (s, e); the last bar may be a short stub."""
    mins: List[int] = []
    m = s + step
    while m < e:
        mins.append(m)
        m += step
    mins.append(e)
    return mins


def _market_session_grids(market: str, timescale: str) -> List[List[int]]:
    """Per-session close-minute grids (1d returns [[market close minute]])."""
    if timescale in DAILY_SINGLE_BAR_SCALES:
        return [[SESSION_TEMPLATES[market][-1][1]]]
    step = TIMESCALE_MINUTES[timescale]
    return [_session_close_minutes(s, e, step)
            for s, e in SESSION_TEMPLATES[market]]


def bars_per_session(market: str, timescale: str) -> List[int]:
    """Number of bars in each session, e.g. US 1h => [7], 2h => [4]; 1d => [1]."""
    if timescale in DAILY_SINGLE_BAR_SCALES:
        return [1]
    return [len(g) for g in _market_session_grids(market, timescale)]


def bars_per_day(market: str, timescale: str) -> int:
    """Total bars per trading day (ashare 1h => 4, US 1h => 7, any 1d => 1)."""
    return int(sum(bars_per_session(market, timescale)))


def _close_minute(market: str) -> int:
    """Market close minute of the day (1440 maps to 0)."""
    return SESSION_TEMPLATES[market][-1][1] % 1440


def _daily_grid_minutes(market: str, timescale: str) -> List[int]:
    """Close minutes of all bars in a day (1440 means next-day 00:00)."""
    out: List[int] = []
    for grid in _market_session_grids(market, timescale):
        out.extend(grid)
    return out


def _owning_days(idx: pd.DatetimeIndex, market: str) -> pd.DatetimeIndex:
    """Owning day of each bar: 24/7 markets shift 00:00 closes back by 1ns."""
    if SESSION_TEMPLATES[market][-1][1] != 1440:
        return idx
    return idx - pd.Timedelta(1, "ns")


def gen_calendar(
    timestamps: Union[Sequence[TimestampLike], pd.DatetimeIndex, np.ndarray],
    market: str,
    timescale: str,
) -> Dict[str, np.ndarray]:
    """Per-bar calendar features.

    Returns:
        clock [N,16] float32: phi = 2*pi*minute_of_day/1440, [sin(k*phi), cos(k*phi)] for k=1..8
        sess  [N,2]  float32: [bars_since_open, bars_to_close] / bars_per_session, in [0,1]
        dow   [N]    int64: day of week (0 = Monday)
        month [N]    int64: month (0 = January)
        yday  [N,8]  float32: [sin(k*phi_y), cos(k*phi_y)] for k=1..4,
              phi_y = 2*pi*(dayofyear-1)/year_length
    For 1d scales sess is fixed at 0.5/0.5 and clock uses the market close minute.
    """
    idx = pd.DatetimeIndex(timestamps)
    n = len(idx)
    own = _owning_days(idx, market)
    dow = own.dayofweek.to_numpy().astype(np.int64)
    month = (own.month.to_numpy() - 1).astype(np.int64)
    # Phase uses the real year length; sin/cos are computed on unique phases only.
    year_len = np.where(np.asarray(own.is_leap_year), 366.0, 365.0)
    phi_y = 2.0 * np.pi * (own.dayofyear.to_numpy().astype(np.float64) - 1.0) / year_len
    ky = np.arange(1, 5, dtype=np.float64)
    uq_y, inv_y = np.unique(phi_y, return_inverse=True)
    ang_y = uq_y[:, None] * ky[None, :]
    yday_u = np.empty((len(uq_y), 8), dtype=np.float32)
    yday_u[:, 0::2] = np.sin(ang_y)
    yday_u[:, 1::2] = np.cos(ang_y)
    yday = yday_u[inv_y]

    if timescale in DAILY_SINGLE_BAR_SCALES:
        minutes = np.full(n, _close_minute(market), dtype=np.float64)
        sess = np.full((n, 2), 0.5, dtype=np.float32)
    else:
        minutes = (idx.hour * 60 + idx.minute).to_numpy().astype(np.float64)
        grids = _market_session_grids(market, timescale)
        sessions = SESSION_TEMPLATES[market]
        # a 00:00 close on a 24/7 market maps back to 1440
        m = minutes.copy()
        if sessions[-1][1] == 1440:
            m[m == 0.0] = 1440.0
        sess = np.zeros((n, 2), dtype=np.float32)
        placed = np.zeros(n, dtype=bool)
        # locate each bar by exact match on the session grid
        for grid in grids:
            b = len(grid)
            garr = np.asarray(grid, dtype=np.float64)
            pos = np.searchsorted(garr, m)
            in_range = (~placed) & (pos < b)
            hit = in_range.copy()
            if in_range.any():
                hit[in_range] = garr[pos[in_range]] == m[in_range]
            if hit.any():
                j = pos[hit]
                sess[hit, 0] = j / b
                sess[hit, 1] = (b - 1 - j) / b
                placed |= hit
        if not placed.all():
            # off-grid timestamps: snap to the nearest session edge
            for i in np.nonzero(~placed)[0]:
                mi = m[i]
                dists = [min(abs(mi - s), abs(mi - e)) for s, e in sessions]
                kk = int(np.argmin(dists))
                b = len(grids[kk])
                j = 0 if abs(mi - sessions[kk][0]) <= abs(mi - sessions[kk][1]) else b - 1
                sess[i, 0] = j / b
                sess[i, 1] = (b - 1 - j) / b

    phi = 2.0 * np.pi * (minutes % 1440.0) / 1440.0
    k = np.arange(1, 9, dtype=np.float64)
    uq_c, inv_c = np.unique(phi, return_inverse=True)
    ang = uq_c[:, None] * k[None, :]
    clock_u = np.empty((len(uq_c), 16), dtype=np.float32)
    clock_u[:, 0::2] = np.sin(ang)
    clock_u[:, 1::2] = np.cos(ang)
    clock = clock_u[inv_c]

    return {"clock": clock, "sess": sess, "dow": dow, "month": month, "yday": yday}


def load_trading_days(path: Union[str, Path]) -> TradingDays:
    """Read a trading-day CSV (first column YYYYMMDD) into ascending datetime64[D].

    Returns None if the file is missing, or (with a warning) if it cannot be parsed.
    """
    p = Path(path)
    if not p.is_file():
        return None
    try:
        col = pd.read_csv(p, encoding="utf-8-sig").iloc[:, 0].astype(str)
        days = pd.to_datetime(col, format="%Y%m%d", errors="coerce").dropna()
        arr = np.sort(days.to_numpy().astype("datetime64[D]"))
        return arr if len(arr) else None
    except Exception as e:  # noqa: BLE001
        warnings.warn(f"交易日表解析失败（{p}）：{e}；回退只跳周末口径",
                      RuntimeWarning, stacklevel=2)
        return None


def load_market_trading_days(data_root: Union[str, Path],
                             market: str) -> TradingDays:
    """Load the trading-day table for a market.

    Tries <data_root>/<market>/trade_dates.csv, then <data_root>/trade_dates.csv,
    else returns None.
    """
    root = Path(data_root)
    td = load_trading_days(root / str(market) / "trade_dates.csv")
    if td is None:
        td = load_trading_days(root / "trade_dates.csv")
    return td


def _is_trading_day(day: pd.Timestamp, trading_days: TradingDays) -> bool:
    """Whether day is a trading day (weekday check if no table or beyond its end)."""
    if trading_days is None:
        return day.dayofweek < 5
    d64 = np.datetime64(day.date())
    if d64 > trading_days[-1]:
        return day.dayofweek < 5
    i = int(np.searchsorted(trading_days, d64))
    return i < len(trading_days) and trading_days[i] == d64


def gen_future_timestamps(
    last_ts: TimestampLike,
    n: int,
    market: str,
    timescale: str,
    trading_days: TradingDays = None,
) -> pd.DatetimeIndex:
    """Close timestamps of the next n bars after last_ts.

    Holidays are skipped if trading_days is given; otherwise only Saturdays and
    Sundays (so 24/7 markets are treated as weekday-only here).
    """
    ts = pd.Timestamp(last_ts)
    grid = _daily_grid_minutes(market, timescale)
    out: List[pd.Timestamp] = []
    day = ts.normalize()
    while len(out) < n:
        if _is_trading_day(day, trading_days):
            for m in grid:
                cand = day + pd.Timedelta(minutes=m)
                if cand > ts:
                    out.append(cand)
                    if len(out) == n:
                        break
        day += pd.Timedelta(days=1)
    return pd.DatetimeIndex(out)


def _expected_next_ns(idx: pd.DatetimeIndex, market: str, timescale: str,
                      trading_days: TradingDays = None) -> np.ndarray:
    """Vectorized close time (epoch ns) of the bar after each timestamp.

    Matches gen_future_timestamps(ts, 1, ...)[0].
    """
    grid_sec = np.asarray(_daily_grid_minutes(market, timescale), dtype=np.int64) * 60
    day_ns = idx.normalize().asi8
    sec = (idx.asi8 - day_ns) // 1_000_000_000
    dow = idx.dayofweek.to_numpy()
    # first grid point strictly after the current time
    pos = np.searchsorted(grid_sec, sec, side="right")
    has_more = pos < len(grid_sec)
    # weekend-only fallback: Fri +3, Sat +2, Sun +1, otherwise +1
    shift = np.where(dow >= 5, 7 - dow, np.where(dow == 4, 3, 1)).astype(np.int64)
    fallback_day = day_ns + shift * 86_400_000_000_000
    if trading_days is None:
        same_day = (dow < 5) & has_more
        exp_day = np.where(same_day, day_ns, fallback_day)
    else:
        td_ns = trading_days.astype("datetime64[ns]").astype(np.int64)
        beyond = day_ns > td_ns[-1]
        li = np.searchsorted(td_ns, day_ns, side="left")
        is_td = (li < len(td_ns)) & (td_ns[np.minimum(li, len(td_ns) - 1)] == day_ns)
        same_day = np.where(beyond, dow < 5, is_td) & has_more
        # next trading day strictly after today; fall back past the table end
        ri = np.searchsorted(td_ns, day_ns, side="right")
        next_td = td_ns[np.minimum(ri, len(td_ns) - 1)]
        exhausted = ri >= len(td_ns)
        next_day = np.where(beyond | exhausted, fallback_day, next_td)
        exp_day = np.where(same_day, day_ns, next_day)
    exp_sec = np.where(same_day, grid_sec[np.minimum(pos, len(grid_sec) - 1)], grid_sec[0])
    return exp_day + exp_sec * 1_000_000_000


def detect_events(
    timestamps: Union[Sequence[TimestampLike], pd.DatetimeIndex, np.ndarray],
    market: str,
    timescale: str,
    prev_ts: Optional[TimestampLike] = None,
    gap_multiplier: float = 3.0,
    trading_days: TradingDays = None,
) -> np.ndarray:
    """Tag each bar with an event code (int64 [N]).

    - 2: first bar of the series (when prev_ts is given, the first bar is compared
      against prev_ts like any other bar).
    - 1: gap to the previous bar exceeds gap_multiplier times the expected gap
      from the calendar (overnight, lunch, weekends and holidays are not gaps).
    - 0: otherwise.
    """
    idx = pd.DatetimeIndex(timestamps)
    n = len(idx)
    ev = np.zeros(n, dtype=np.int64)
    if n == 0:
        return ev
    if prev_ts is None:
        ev[0] = 2
        start = 1
        prev_idx = idx[:-1]
    else:
        start = 0
        prev_idx = pd.DatetimeIndex([pd.Timestamp(prev_ts)]).append(idx[:-1])
    if n > start:
        expected_ns = _expected_next_ns(prev_idx, market, timescale, trading_days)
        expected_gap = (expected_ns - prev_idx.asi8) / 1e9
        actual_gap = (idx[start:].asi8 - prev_idx.asi8) / 1e9
        ev[start:] = np.where(actual_gap > gap_multiplier * expected_gap, 1, ev[start:])
    return ev


def attach_window_calendar(
    timestamps: Union[Sequence[TimestampLike], pd.DatetimeIndex, np.ndarray],
    market: str,
    timescale: str,
    n_ctx: int,
    events: Optional[np.ndarray] = None,
    prev_ts: Optional[TimestampLike] = None,
    trading_days: TradingDays = None,
) -> Dict[str, np.ndarray]:
    """Calendar features and events for a (ctx + tgt) window.

    Args:
        n_ctx: length of the context part; event is forced to 0 after it.
        events: optional precomputed events; computed from timestamps if None.
        prev_ts: timestamp before the window (only used when events is None).
        trading_days: optional trading-day table (only used when events is None).
    """
    cal = gen_calendar(timestamps, market, timescale)
    if events is None:
        event = detect_events(timestamps, market, timescale, prev_ts=prev_ts,
                              trading_days=trading_days)
    else:
        event = np.asarray(events, dtype=np.int64).copy()
        if event.shape[0] != len(cal["dow"]):
            raise ValueError("events 长度必须与 timestamps 一致")
    event = event.astype(np.int64, copy=True)
    event[n_ctx:] = 0
    cal["event"] = event
    return cal

```

---

### `kit_v1/data/features.py`

```python
"""Candle features and their inverse (float64, numpy).

    r_gap  = ln(O_t / C_{t-1})             open gap (0 for the first bar)
    r_body = ln(C_t / O_t)                 body
    r_up   = ln(H_t / max(O_t, C_t)) >= 0  upper shadow
    r_dn   = ln(min(O_t, C_t) / L_t) >= 0  lower shadow
    v_t    = ln((V_t + 1) / (EMA_t + 1))   log volume relative to its EMA

EMA_t uses only V_0..V_{t-1} (EMA_0 = V_0, so v_0 = 0):
    EMA_{t+1} = (1 - alpha) * EMA_t + alpha * V_t,  alpha = 1 - 2^(-1/half_life_bars)
"""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np

# Feature order; also the feature part of the stats.json keys.
FEATURE_NAMES: Tuple[str, ...] = ("r_gap", "r_body", "r_up", "r_dn", "v")


def ema_alpha(half_life_bars: float) -> float:
    """EMA smoothing factor from a half-life in bars."""
    if half_life_bars <= 0:
        raise ValueError(f"half_life_bars 必须为正数，收到 {half_life_bars}")
    return float(1.0 - 2.0 ** (-1.0 / half_life_bars))


def compute_volume_ema(volume: np.ndarray, half_life_bars: float) -> np.ndarray:
    """Volume EMA where EMA[t] depends only on V[0..t-1]; EMA[0] = V[0]."""
    v = np.asarray(volume, dtype=np.float64)
    if v.ndim != 1:
        raise ValueError("volume 必须是一维数组")
    n = v.shape[0]
    alpha = ema_alpha(half_life_bars)
    if n == 0:
        return np.zeros(0, dtype=np.float64)
    import pandas as pd
    y = pd.Series(v).ewm(alpha=alpha, adjust=False).mean().to_numpy()
    ema = np.empty(n, dtype=np.float64)
    ema[0] = v[0]
    ema[1:] = y[:-1]
    return ema


def compute_features(
    open_: np.ndarray,
    high: np.ndarray,
    low: np.ndarray,
    close: np.ndarray,
    volume: np.ndarray,
    half_life_bars: float,
) -> Dict[str, np.ndarray]:
    """OHLCV -> dict of the 5 features (float64 arrays).

    Args:
        open_/high/low/close/volume: 1-D arrays of equal length (adjusted prices).
        half_life_bars: volume EMA half-life in bars.
    """
    o = np.asarray(open_, dtype=np.float64)
    h = np.asarray(high, dtype=np.float64)
    l = np.asarray(low, dtype=np.float64)
    c = np.asarray(close, dtype=np.float64)
    vol = np.asarray(volume, dtype=np.float64)
    n = o.shape[0]
    if not (h.shape[0] == l.shape[0] == c.shape[0] == vol.shape[0] == n):
        raise ValueError("OHLCV 各数组长度必须一致")

    r_gap = np.zeros(n, dtype=np.float64)
    if n > 1:
        r_gap[1:] = np.log(o[1:] / c[:-1])
    r_body = np.log(c / o)
    body_hi = np.maximum(o, c)
    body_lo = np.minimum(o, c)
    r_up = np.log(h / body_hi)   # H >= max(O,C) => r_up >= 0
    r_dn = np.log(body_lo / l)   # L <= min(O,C) => r_dn >= 0

    ema = compute_volume_ema(vol, half_life_bars)
    v_feat = np.log((vol + 1.0) / (ema + 1.0))

    return {"r_gap": r_gap, "r_body": r_body, "r_up": r_up, "r_dn": r_dn, "v": v_feat}


def invert_features(
    r_gap: np.ndarray,
    r_body: np.ndarray,
    r_up: np.ndarray,
    r_dn: np.ndarray,
    v: np.ndarray,
    prev_close: float,
    prev_ema: float,
    half_life_bars: float,
) -> Dict[str, np.ndarray]:
    """Rebuild OHLCV from features by chaining from the previous bar.

    Args:
        prev_close: close before the first bar. For a round trip with
            compute_features, pass the first open.
        prev_ema: volume EMA at the first bar. For a round trip, pass the first volume.
        half_life_bars: EMA half-life, same as used for encoding.

    Volume is clamped to >= 0.
    """
    r_gap = np.asarray(r_gap, dtype=np.float64)
    r_body = np.asarray(r_body, dtype=np.float64)
    r_up = np.asarray(r_up, dtype=np.float64)
    r_dn = np.asarray(r_dn, dtype=np.float64)
    v = np.asarray(v, dtype=np.float64)
    n = r_gap.shape[0]

    alpha = ema_alpha(half_life_bars)
    o = np.empty(n, dtype=np.float64)
    h = np.empty(n, dtype=np.float64)
    l = np.empty(n, dtype=np.float64)
    c = np.empty(n, dtype=np.float64)
    vol = np.empty(n, dtype=np.float64)

    c_prev = float(prev_close)
    ema = float(prev_ema)
    for t in range(n):
        o[t] = c_prev * np.exp(r_gap[t])
        c[t] = o[t] * np.exp(r_body[t])
        h[t] = max(o[t], c[t]) * np.exp(r_up[t])
        l[t] = min(o[t], c[t]) * np.exp(-r_dn[t])
        vol[t] = max((ema + 1.0) * np.exp(v[t]) - 1.0, 0.0)
        ema = (1.0 - alpha) * ema + alpha * vol[t]
        c_prev = c[t]

    return {"open": o, "high": h, "low": l, "close": c, "volume": vol}

```

---

### `kit_v1/data/normalize.py`

```python
"""Per-bucket robust normalization with tanh soft clipping.

- Buckets are (market, timescale, feature): x' = x / (1.4826 * MAD), fitted only
  on data up to train_end (inclusive). The mean is not subtracted.
- Soft clip: x'' = c * tanh(x' / c), c = 6.0.
- stats.json keys: "<market>|<timescale>|<feature>" -> scale.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Dict, Union

import numpy as np
import pandas as pd

from kit_v1.data.calendar import bars_per_day
from kit_v1.data.features import FEATURE_NAMES, compute_features

DEFAULT_SOFT_CLIP_C: float = 6.0
_MAD_CONST: float = 1.4826


def stats_key(market: str, timescale: str, feature: str) -> str:
    """Build a stats.json key."""
    return f"{market}|{timescale}|{feature}"


def fit_mad_scale(x: np.ndarray) -> float:
    """Robust scale 1.4826 * MAD; falls back to max(std, 1e-8) if it is below 1e-8."""
    arr = np.asarray(x, dtype=np.float64)
    med = float(np.median(arr))
    scale = _MAD_CONST * float(np.median(np.abs(arr - med)))
    if scale < 1e-8:
        scale = max(float(np.std(arr)), 1e-8)
    return float(scale)


def _end_of_day(ts: Union[str, pd.Timestamp]) -> pd.Timestamp:
    """If ts is a bare date, extend it to the last nanosecond of that day."""
    t = pd.Timestamp(ts)
    if t == t.normalize():
        t = t + pd.Timedelta(days=1) - pd.Timedelta(nanoseconds=1)
    return t


def fit_stats(
    data_root: Union[str, Path],
    train_end: Union[str, pd.Timestamp],
    half_life_days: float = 5.0,
) -> Dict[str, float]:
    """Fit MAD scales per (market, timescale, feature) over a data tree.

    Layout: <data_root>/<market>/<timescale>/<instrument_id>.parquet with columns
    datetime (tz-naive), open, high, low, close, volume. Only rows with
    datetime <= train_end (whole day) are used.

    Args:
        half_life_days: volume EMA half-life in trading days; converted to bars
            with bars_per_day(market, timescale).
    """
    root = Path(data_root)
    cutoff = _end_of_day(train_end)
    buckets: Dict[str, list] = {}
    for market_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        market = market_dir.name
        for ts_dir in sorted(p for p in market_dir.iterdir() if p.is_dir()):
            timescale = ts_dir.name
            hl_bars = half_life_days * bars_per_day(market, timescale)
            for pq in sorted(ts_dir.glob("*.parquet")):
                try:
                    # push the datetime filter down to pyarrow to cut IO
                    df = pd.read_parquet(
                        pq, columns=["datetime", "open", "high", "low",
                                     "close", "volume"],
                        filters=[("datetime", "<=", cutoff)])
                except Exception:
                    # fallback: read everything
                    df = pd.read_parquet(pq)
                df = df[pd.DatetimeIndex(df["datetime"]) <= cutoff]
                if len(df) < 2:
                    continue
                feats = compute_features(
                    df["open"].to_numpy(),
                    df["high"].to_numpy(),
                    df["low"].to_numpy(),
                    df["close"].to_numpy(),
                    df["volume"].to_numpy(),
                    half_life_bars=hl_bars,
                )
                for name in FEATURE_NAMES:
                    buckets.setdefault(stats_key(market, timescale, name), []).append(
                        feats[name]
                    )
    stats: Dict[str, float] = {}
    for key, chunks in buckets.items():
        stats[key] = fit_mad_scale(np.concatenate(chunks))
    return stats


def save_stats(stats: Dict[str, float], path: Union[str, Path]) -> None:
    """Write stats to a JSON file."""
    path = Path(path)
    os.makedirs(path.parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, sort_keys=True, ensure_ascii=False)


def load_stats(path: Union[str, Path]) -> Dict[str, float]:
    """Read stats from a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        return {str(k): float(v) for k, v in json.load(f).items()}


def normalize(
    x: np.ndarray,
    scale: float,
    c: float = DEFAULT_SOFT_CLIP_C,
) -> np.ndarray:
    """y = c * tanh((x / scale) / c), clipped to the open interval (-c, c)."""
    xp = np.asarray(x, dtype=np.float64) / float(scale)
    y = c * np.tanh(xp / c)
    bound = c * (1.0 - 1e-9)
    return np.clip(y, -bound, bound)


def denormalize(
    y: np.ndarray,
    scale: float,
    c: float = DEFAULT_SOFT_CLIP_C,
) -> np.ndarray:
    """Inverse of normalize; y/c is clamped to +/-(1-1e-6) to keep atanh finite."""
    r = np.asarray(y, dtype=np.float64) / c
    r = np.clip(r, -(1.0 - 1e-6), 1.0 - 1e-6)
    return np.arctanh(r) * c * float(scale)

```

---

### `kit_v1/infer/__init__.py`

```python
"""Inference: sampling, post-processing and window preparation."""
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.postprocess import (apply_limit_projection,
                                         denormalize_paths, paths_to_ohlcv,
                                         summarize_paths)
from kit_v1.infer.sampler import flow_sample, make_nohist_cond
from kit_v1.infer.window import prepare_inference_window

__all__ = [
    "load_model_and_config",
    "flow_sample",
    "make_nohist_cond",
    "denormalize_paths",
    "paths_to_ohlcv",
    "apply_limit_projection",
    "summarize_paths",
    "prepare_inference_window",
]

```

---

### `kit_v1/infer/loader.py`

```python
"""Checkpoint loading for inference."""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Tuple

import torch

from kit_v1.config import Config, get_config
from kit_v1.model import KlineDiT


def load_model_and_config(
    ckpt_path: str, preset: str, seed: int, config_path: Optional[str] = None
) -> Tuple[KlineDiT, Config]:
    """Load a checkpoint (EMA weights preferred), or build a random-init model if ckpt_path is "none"."""
    if ckpt_path.lower() == "none":
        torch.manual_seed(seed)
        cfg = get_config(preset)
        if config_path is not None:
            cfg = Config.load_yaml(config_path, base=cfg)
        model = KlineDiT(cfg.model)
        print(f"[warn] --ckpt none: using randomly initialized {preset!r} model"
              + (f"(YAML override: {config_path})" if config_path else "")
              + " (smoke test only)")
        return model, cfg
    p = Path(ckpt_path)
    if not p.is_file():
        raise FileNotFoundError(
            f"checkpoint not found: {p} (without training artifacts, use --ckpt none --preset tiny for a smoke test)")
    ckpt = torch.load(p, map_location="cpu", weights_only=False)
    if "yday_dim" not in ckpt.get("config", {}).get("model", {}):
        raise RuntimeError(
            f"checkpoint {p} predates the month/yday calendar features; an old "
            "ckpt run on new code gets untrained month/yday embeddings, so behavior differs from "
            "the trained version; run inference with the old code or retrain.")
    cfg = Config.from_dict(ckpt["config"])
    model = KlineDiT(cfg.model)
    # EMA holds parameters only; merge it over the model state
    state = dict(model.state_dict())
    ema = ckpt.get("ema")
    if ema:
        # accept either {"shadow": {...}} or a flat param dict
        shadow = ema["shadow"] if isinstance(ema, dict) and "shadow" in ema else ema
        state.update({k: v.to(torch.float32) for k, v in shadow.items()})
        print(f"[info] loaded EMA weights (step={ckpt.get('step')})")
    else:
        state.update(ckpt["model"])
        print(f"[warn] checkpoint has no ema key, falling back to model weights (step={ckpt.get('step')})")
    model.load_state_dict(state)
    return model, cfg

```

---

### `kit_v1/infer/postprocess.py`

```python
"""Post-processing: denormalize, rebuild OHLCV, limit-band projection, path summaries (numpy float64)."""
from __future__ import annotations

from typing import Dict, Mapping, Optional, Union

import numpy as np
import torch

from kit_v1.data.features import FEATURE_NAMES, invert_features
from kit_v1.data.normalize import DEFAULT_SOFT_CLIP_C, denormalize, stats_key

# quantile bands
QUANTILES = (0.05, 0.25, 0.50, 0.75, 0.95)
_Q_KEYS = ("q05", "q25", "q50", "q75", "q95")

ArrayLike = Union[np.ndarray, torch.Tensor]


def _to_numpy(x: ArrayLike) -> np.ndarray:
    """Tensor / array -> float64 ndarray."""
    if isinstance(x, torch.Tensor):
        x = x.detach().cpu().numpy()
    return np.asarray(x, dtype=np.float64)


def denormalize_paths(
    paths: ArrayLike,
    market: str,
    timescale: str,
    stats: Mapping[str, float],
    c: float = DEFAULT_SOFT_CLIP_C,
) -> np.ndarray:
    """Denormalize per feature using stats. paths: [..., 5] in FEATURE_NAMES order; same shape returned."""
    arr = _to_numpy(paths)
    if arr.shape[-1] != len(FEATURE_NAMES):
        raise ValueError(f"paths last dim must be {len(FEATURE_NAMES)}, got {arr.shape}")
    out = np.empty_like(arr)
    for j, name in enumerate(FEATURE_NAMES):
        scale = float(stats[stats_key(market, timescale, name)])
        out[..., j] = denormalize(arr[..., j], scale, c=c)
    return out


def paths_to_ohlcv(
    feats: ArrayLike,
    prev_close: float,
    prev_ema: float,
    half_life_bars: float,
) -> Dict[str, np.ndarray]:
    """Convert denormalized feature paths [K,Lh,5] to OHLCV paths.

    Each path is rebuilt independently from prev_close / prev_ema, with r_up and r_dn clamped to >= 0.
    Returns {"open","high","low","close","volume"} -> [K,Lh].
    """
    arr = _to_numpy(feats)
    if arr.ndim != 3 or arr.shape[-1] != len(FEATURE_NAMES):
        raise ValueError(f"feats must be [K,Lh,5], got {arr.shape}")
    K, Lh, _ = arr.shape
    out = {k: np.empty((K, Lh), dtype=np.float64)
           for k in ("open", "high", "low", "close", "volume")}
    for k in range(K):
        p = arr[k]
        ohlcv = invert_features(
            r_gap=p[:, 0],
            r_body=p[:, 1],
            r_up=np.maximum(p[:, 2], 0.0),   # keeps H >= max(O,C)
            r_dn=np.maximum(p[:, 3], 0.0),   # keeps L <= min(O,C)
            v=p[:, 4],
            prev_close=float(prev_close),
            prev_ema=float(prev_ema),
            half_life_bars=float(half_life_bars),
        )
        for name in out:
            out[name][k] = ohlcv[name]
    return out


def apply_limit_projection(
    ohlcv: Mapping[str, np.ndarray],
    prev_close: float,
    limit_rate: Optional[float],
) -> Dict[str, np.ndarray]:
    """Clamp O/H/L/C bar by bar to [pc*(1-rate), pc*(1+rate)], where pc is the previous projected close.

    H/L are then made consistent with O/C. Returns copies unchanged if limit_rate is None.
    """
    o = _to_numpy(ohlcv["open"]).copy()
    h = _to_numpy(ohlcv["high"]).copy()
    l = _to_numpy(ohlcv["low"]).copy()
    c = _to_numpy(ohlcv["close"]).copy()
    v = _to_numpy(ohlcv["volume"]).copy()
    if limit_rate is None:
        return {"open": o, "high": h, "low": l, "close": c, "volume": v}
    rate = float(limit_rate)
    if o.ndim == 1:  # single path [Lh] is allowed
        o, h, l, c = o[None], h[None], l[None], c[None]
        v = v[None]
        squeeze = True
    else:
        squeeze = False
    K, Lh = o.shape
    pc = np.full(K, float(prev_close), dtype=np.float64)
    for t in range(Lh):
        lo, hi = pc * (1.0 - rate), pc * (1.0 + rate)
        o[:, t] = np.clip(o[:, t], lo, hi)
        c[:, t] = np.clip(c[:, t], lo, hi)
        h[:, t] = np.clip(h[:, t], lo, hi)
        l[:, t] = np.clip(l[:, t], lo, hi)
        h[:, t] = np.maximum(h[:, t], np.maximum(o[:, t], c[:, t]))
        l[:, t] = np.minimum(l[:, t], np.minimum(o[:, t], c[:, t]))
        pc = c[:, t]
    if squeeze:
        o, h, l, c, v = o[0], h[0], l[0], c[0], v[0]
    return {"open": o, "high": h, "low": l, "close": c, "volume": v}


def _band(x: np.ndarray, axis: int = 0) -> Dict[str, np.ndarray]:
    """Quantile bands along the sample axis."""
    qs = np.quantile(x, QUANTILES, axis=axis)
    return {k: qs[i] for i, k in enumerate(_Q_KEYS)}


def _dist(samples: np.ndarray) -> Dict[str, np.ndarray]:
    """Samples plus their quantiles."""
    d: Dict[str, np.ndarray] = {"samples": samples}
    d.update(_band(samples, axis=0))
    return d


def summarize_paths(
    paths: Union[ArrayLike, Mapping[str, np.ndarray]],
    prev_close: Optional[float] = None,
) -> Dict[str, object]:
    """Summarize a set of paths.

    paths is either denormalized features [K,Lh,5] or an OHLCV dict of [K,Lh] arrays.
    For an OHLCV dict, the first return uses prev_close, or ln(C_0/O_0) if it is None.

    Returns:
        close_return_bands  per-bar quantile bands of close log return, each [Lh]
        channel_bands       {channel: per-bar quantile bands}
        terminal_return     cumulative log return over Lh (samples + quantiles)
        max_drawdown        per-path max drawdown (samples + quantiles)
        realized_vol        per-path std of per-bar log returns (samples + quantiles)
    """
    if isinstance(paths, Mapping):
        close = _to_numpy(paths["close"])                            # [K,Lh]
        r = np.empty_like(close)
        if prev_close is not None:
            r[:, 0] = np.log(close[:, 0] / float(prev_close))
        else:
            r[:, 0] = np.log(close[:, 0] / _to_numpy(paths["open"])[:, 0])
        if close.shape[1] > 1:
            r[:, 1:] = np.diff(np.log(close), axis=1)
        channel_bands = {name: _band(_to_numpy(paths[name]), axis=0)
                         for name in ("open", "high", "low", "close", "volume")}
    else:
        arr = _to_numpy(paths)                                       # [K,Lh,5]
        if arr.ndim != 3 or arr.shape[-1] != len(FEATURE_NAMES):
            raise ValueError(f"paths must be [K,Lh,5] or an ohlcv dict, got {arr.shape}")
        r = arr[:, :, 0] + arr[:, :, 1]  # close-to-close log return
        channel_bands = {name: _band(arr[:, :, j], axis=0)
                         for j, name in enumerate(FEATURE_NAMES)}

    terminal = r.sum(axis=1)                                         # [K]
    # max drawdown of the cumulative log return, starting from 0
    cum = np.cumsum(r, axis=1)                                       # [K,Lh]
    run_max = np.maximum.accumulate(np.maximum(cum, 0.0), axis=1)
    max_dd = (run_max - cum).max(axis=1)                             # [K]
    # 0 when Lh == 1
    rv = r.std(axis=1, ddof=1) if r.shape[1] > 1 else np.zeros(r.shape[0])

    return {
        "close_return_bands": _band(r, axis=0),
        "channel_bands": channel_bands,
        "terminal_return": _dist(terminal),
        "max_drawdown": _dist(max_dd),
        "realized_vol": _dist(rv),
    }

```

---

### `kit_v1/infer/sampler.py`

```python
"""Rectified Flow sampler (Euler / Heun).

Convention: z_t = (1 - t)*x + t*eps, t=1 is pure noise, dz/dt = v.
Sampling integrates t from 1 to 0 with z <- z - dt*v. The context part stays clean;
only the target part is updated.
"""
from __future__ import annotations

import contextlib
from typing import Dict, Optional

import torch

# cond fields expanded along K
_COND_KEYS = ("clock", "sess", "dow", "event", "month", "yday",
              "market", "sector", "inst", "scale", "pad_mask")
# identity ids zeroed in the unconditional CFG branch (embedding slot 0 = null)
_CFG_NULL_KEYS = ("market", "sector", "inst", "scale")
# per-bar conditions zeroed over the context in the no-history branch
_HIST_NULL_KEYS = ("clock", "sess", "dow", "event", "month", "yday")


def make_nohist_cond(
    cond: Dict[str, torch.Tensor], Lc: int
) -> Dict[str, torch.Tensor]:
    """Build the "no history" condition: the first Lc positions get zeroed inputs and pad_mask=False.

    Identity ids are kept. A missing pad_mask is treated as all valid. The caller must also zero the context of z.
    """
    out = dict(cond)
    for k in _HIST_NULL_KEYS:
        v = cond[k].clone()
        v[:, :Lc] = 0
        out[k] = v
    pm = cond.get("pad_mask")
    if pm is None:
        ref = cond["clock"]
        pm = torch.ones(ref.shape[0], ref.shape[1], dtype=torch.bool,
                        device=ref.device)
    else:
        pm = pm.clone()
    pm[:, :Lc] = False
    out["pad_mask"] = pm
    return out


def _chunked_forward(
    model: torch.nn.Module,
    z_full: torch.Tensor,
    t_vec: torch.Tensor,
    cond: Dict[str, torch.Tensor],
    Lh: int,
    chunk_size: int,
) -> torch.Tensor:
    """Forward in chunks along the batch dim to limit memory."""
    n = z_full.shape[0]
    if n <= chunk_size:
        return model(z_full, t_vec, cond, Lh)
    outs = []
    for s in range(0, n, chunk_size):
        e = min(s + chunk_size, n)
        sub = {k: v[s:e] for k, v in cond.items()}
        outs.append(model(z_full[s:e], t_vec[s:e], sub, Lh))
    return torch.cat(outs, dim=0)


# precision -> autocast dtype
_INFER_DTYPES = {"fp32": None, "fp16": torch.float16, "bf16": torch.bfloat16}


def _autocast(precision: str, device: torch.device):
    """autocast for bf16/fp16 on CUDA; a no-op for fp32 or CPU."""
    if precision not in _INFER_DTYPES:
        raise ValueError(f"unknown precision: {precision!r} (choose fp32/fp16/bf16)")
    dt = _INFER_DTYPES[precision]
    if dt is None or device.type != "cuda":
        return contextlib.nullcontext()
    return torch.autocast(device_type=device.type, dtype=dt)


@torch.no_grad()
def flow_sample(
    model: torch.nn.Module,
    x_ctx: torch.Tensor,
    cond: Dict[str, torch.Tensor],
    Lh: int,
    steps: int = 32,
    solver: str = "euler",
    n_paths: int = 64,
    cfg_w: float = 1.0,
    hist_cfg_w: float = 1.0,
    generator: Optional[torch.Generator] = None,
    device: Optional[torch.device] = None,
    chunk_size: int = 256,
    precision: str = "fp32",
) -> torch.Tensor:
    """Sample n_paths future paths per window, in normalized feature space.

    Args:
        model: KlineDiT, forward(z, t, cond, Lh) -> velocity [B',Lh,F].
        x_ctx: [B,Lc,F] clean history.
        cond: window conditions with L=Lc+Lh. clock [B,L,16], sess [B,L,2], yday [B,L,8] (float32);
            dow/event/month [B,L] and market/sector/inst/scale [B] (int64);
            pad_mask [B,L] bool (optional).
        steps: number of integration steps, uniform from t=1 to 0.
        solver: "euler" or "heun" (the last step is always Euler).
        cfg_w: identity guidance weight; 1.0 disables it.
        hist_cfg_w: history guidance weight; 1.0 disables it. Guided velocity is
            v_full + (cfg_w-1)*(v_full-v_noid) + (hist_cfg_w-1)*(v_full-v_nohist).
        generator: controls the initial noise (one torch.randn call of shape (B*K, Lh, F)).
        device: defaults to the model's device.
        chunk_size: max sequences per forward pass.
        precision: "fp32", "bf16" or "fp16". Only the model forward runs in low precision.

    Returns:
        paths [B,K,Lh,F].
    """
    if solver not in ("euler", "heun"):
        raise ValueError(f"solver must be euler/heun, got {solver!r}")
    if steps < 1:
        raise ValueError(f"steps must be >= 1, got {steps}")

    if device is None:
        device = next(model.parameters()).device
    device = torch.device(device)

    B, Lc, F = x_ctx.shape
    K = int(n_paths)
    BK = B * K
    L = Lc + Lh
    if cond["clock"].shape[1] != L:
        raise ValueError(
            f"cond sequence length {cond['clock'].shape[1]} does not match Lc+Lh={L}")

    # expand to a B*K batch
    x_ctx_rep = x_ctx.to(device).repeat_interleave(K, dim=0)        # [BK,Lc,F]
    cond_rep: Dict[str, torch.Tensor] = {}
    for key in _COND_KEYS:
        val = cond.get(key)
        if val is None:
            if key == "pad_mask":
                continue  # optional
            raise KeyError(f"cond is missing required field {key!r}")
        cond_rep[key] = val.to(device).repeat_interleave(K, dim=0)

    use_id_cfg = float(cfg_w) != 1.0
    use_hist_cfg = float(hist_cfg_w) != 1.0
    if use_hist_cfg and "pad_mask" not in cond_rep:
        # the no-history branch needs a pad_mask
        cond_rep["pad_mask"] = torch.ones(BK, L, dtype=torch.bool, device=device)
    # branches: [full] (+ noid) (+ nohist), run in one batched forward
    branch_conds = [cond_rep]
    if use_id_cfg:
        # identity ids zeroed, calendar kept
        branch_conds.append({
            k: (torch.zeros_like(v) if k in _CFG_NULL_KEYS else v)
            for k, v in cond_rep.items()
        })
    if use_hist_cfg:
        # context cleared, identity kept
        branch_conds.append(make_nohist_cond(cond_rep, Lc))
        x_ctx_zero = torch.zeros_like(x_ctx_rep)
    n_br = len(branch_conds)
    if n_br > 1:
        cond_multi = {k: torch.cat([bc[k] for bc in branch_conds], dim=0)
                      for k in branch_conds[0]}

    def velocity(z_tgt: torch.Tensor, t_val: float) -> torch.Tensor:
        """Velocity of the target part; returned in fp32."""
        z_full = torch.cat([x_ctx_rep, z_tgt], dim=1)               # [BK,L,F]
        t_vec = torch.full((BK,), float(t_val),
                           device=device, dtype=x_ctx_rep.dtype)
        with _autocast(precision, device):
            if n_br == 1:
                return _chunked_forward(model, z_full, t_vec, cond_rep, Lh,
                                        chunk_size).float()
            zs = [z_full] * (2 if use_id_cfg else 1)   # full and noid share z
            if use_hist_cfg:
                zs.append(torch.cat([x_ctx_zero, z_tgt], dim=1))  # zeroed ctx
            v_all = _chunked_forward(
                model, torch.cat(zs, dim=0), t_vec.repeat(n_br),
                cond_multi, Lh, chunk_size)
            parts = v_all.chunk(n_br, dim=0)
            v_full = parts[0]
            v = v_full
            i = 1
            if use_id_cfg:
                v = v + (cfg_w - 1.0) * (v_full - parts[i])
                i += 1
            if use_hist_cfg:
                v = v + (hist_cfg_w - 1.0) * (v_full - parts[i])
        return v.float()

    # initial noise
    gen_device = generator.device if generator is not None else torch.device("cpu")
    z_tgt = torch.randn(BK, Lh, F, generator=generator,
                        device=gen_device, dtype=x_ctx_rep.dtype).to(device)

    # t grid from 1 to 0
    grid = torch.linspace(1.0, 0.0, steps + 1)
    for i in range(steps):
        t_cur = float(grid[i])
        t_next = float(grid[i + 1])
        dt = t_cur - t_next                                          # > 0
        v1 = velocity(z_tgt, t_cur)
        if solver == "euler" or i == steps - 1:
            z_tgt = z_tgt - dt * v1
        else:
            # Heun
            z_e = z_tgt - dt * v1
            v2 = velocity(z_e, t_next)
            z_tgt = z_tgt - dt * 0.5 * (v1 + v2)

    return z_tgt.view(B, K, Lh, F)

```

---

### `kit_v1/infer/window.py`

```python
"""Build model inputs from raw K-line history (parquet or DataFrame)."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Mapping, Optional, Union

import numpy as np
import pandas as pd
import torch

from kit_v1.data.calendar import (MARKET_IDS, TIMESCALE_IDS, TimestampLike,
                                     TradingDays, attach_window_calendar,
                                     bars_per_day, gen_future_timestamps)
from kit_v1.data.features import (FEATURE_NAMES, compute_features,
                                     compute_volume_ema, ema_alpha)
from kit_v1.data.normalize import (DEFAULT_SOFT_CLIP_C, normalize,
                                      stats_key)


def prepare_inference_window(
    source: Union[str, Path, pd.DataFrame],
    market: str,
    timescale: str,
    Lc: int,
    Lh: int,
    stats: Mapping[str, float],
    soft_clip_c: float = DEFAULT_SOFT_CLIP_C,
    half_life_days: float = 5.0,
    end_ts: Optional[TimestampLike] = None,
    sector_id: int = 0,
    inst_id: int = 0,
    trading_days: TradingDays = None,
) -> Dict[str, Any]:
    """Build inputs for a single window (batch size 1).

    Args:
        source: parquet path or DataFrame with columns [datetime, open, high, low, close, volume].
        end_ts: last timestamp to use (inclusive); defaults to the last bar.
        sector_id / inst_id: embedding ids; 0 means unknown.
        trading_days: optional trading-day table; without it only weekends are skipped.

    If fewer than Lc bars are available, the front is padded (zeros, pad_mask=False).

    Returns a dict:
        x_ctx           float32 [1,Lc,5] normalized features
        cond            condition dict for the model, L=Lc+Lh
        prev_close      last context close
        prev_ema        volume EMA state at the first future bar
        half_life_bars  volume EMA half-life in bars
        ctx_timestamps  timestamps of the valid context bars
        future_timestamps  timestamps of the Lh future bars
        n_pad           number of padded bars (Lc - valid context length)
    """
    if isinstance(source, (str, Path)):
        df = pd.read_parquet(source)
    else:
        df = source
    ts_all = pd.DatetimeIndex(df["datetime"])
    if end_ts is not None:
        keep = ts_all <= pd.Timestamp(end_ts)
        df = df.loc[keep]
        ts_all = ts_all[keep]
    n_total = len(df)
    if n_total < 2:
        raise ValueError(f"history up to end_ts has only {n_total} bars, cannot build an inference window")

    o = df["open"].to_numpy(dtype=np.float64)
    h = df["high"].to_numpy(dtype=np.float64)
    l = df["low"].to_numpy(dtype=np.float64)
    c = df["close"].to_numpy(dtype=np.float64)
    v = df["volume"].to_numpy(dtype=np.float64)

    # features use all available history so the volume EMA is warmed up
    half_life_bars = float(half_life_days) * bars_per_day(market, timescale)
    feats = compute_features(o, h, l, c, v, half_life_bars=half_life_bars)
    cols = []
    for name in FEATURE_NAMES:
        scale = float(stats[stats_key(market, timescale, name)])
        cols.append(normalize(feats[name], scale, c=soft_clip_c))
    x_all = np.stack(cols, axis=1).astype(np.float32)                # [N,5]

    # last n_eff bars form the context
    n_eff = min(int(Lc), n_total)
    n_pad = int(Lc) - n_eff
    ctx_ts = ts_all[n_total - n_eff:]
    x_ctx = np.zeros((int(Lc), len(FEATURE_NAMES)), dtype=np.float32)
    x_ctx[n_pad:] = x_all[n_total - n_eff:]

    # future timestamps follow the exchange calendar
    fut_ts = gen_future_timestamps(ctx_ts[-1], int(Lh), market, timescale,
                                   trading_days=trading_days)
    window_ts = ctx_ts.append(fut_ts)                                # n_eff + Lh
    # bar just before the context, if any
    prev_ts = ts_all[n_total - n_eff - 1] if n_total > n_eff else None
    cal = attach_window_calendar(window_ts, market, timescale,
                                 n_ctx=n_eff, prev_ts=prev_ts,
                                 trading_days=trading_days)

    # padded positions keep zero calendar features
    L = int(Lc) + int(Lh)
    clock = np.zeros((L, cal["clock"].shape[1]), dtype=np.float32)
    sess = np.zeros((L, 2), dtype=np.float32)
    dow = np.zeros(L, dtype=np.int64)
    month = np.zeros(L, dtype=np.int64)
    yday = np.zeros((L, cal["yday"].shape[1]), dtype=np.float32)
    event = np.zeros(L, dtype=np.int64)
    pad_mask = np.ones(L, dtype=bool)
    clock[n_pad:] = cal["clock"]
    sess[n_pad:] = cal["sess"]
    dow[n_pad:] = cal["dow"]
    month[n_pad:] = cal["month"]
    yday[n_pad:] = cal["yday"]
    event[n_pad:] = cal["event"]
    pad_mask[:n_pad] = False

    # EMA at the first future bar: fold in the last historical volume
    ema = compute_volume_ema(v, half_life_bars)
    alpha = ema_alpha(half_life_bars)
    prev_ema = float((1.0 - alpha) * ema[-1] + alpha * v[-1])

    cond: Dict[str, torch.Tensor] = {
        "clock": torch.from_numpy(clock).unsqueeze(0),               # f32 [1,L,16]
        "sess": torch.from_numpy(sess).unsqueeze(0),                 # f32 [1,L,2]
        "dow": torch.from_numpy(dow).unsqueeze(0),                   # i64 [1,L]
        "event": torch.from_numpy(event).unsqueeze(0),               # i64 [1,L]
        "month": torch.from_numpy(month).unsqueeze(0),               # i64 [1,L]
        "yday": torch.from_numpy(yday).unsqueeze(0),                 # f32 [1,L,8]
        "market": torch.tensor([MARKET_IDS[market]], dtype=torch.int64),
        "sector": torch.tensor([int(sector_id)], dtype=torch.int64),
        "inst": torch.tensor([int(inst_id)], dtype=torch.int64),
        "scale": torch.tensor([TIMESCALE_IDS[timescale]], dtype=torch.int64),
        "pad_mask": torch.from_numpy(pad_mask).unsqueeze(0),         # bool [1,L]
    }
    return {
        "x_ctx": torch.from_numpy(x_ctx).unsqueeze(0),               # f32 [1,Lc,5]
        "cond": cond,
        "prev_close": float(c[-1]),
        "prev_ema": prev_ema,
        "half_life_bars": half_life_bars,
        "ctx_timestamps": ctx_ts,
        "future_timestamps": fut_ts,
        "n_pad": n_pad,
    }

```

---

### `kit_v1/model/__init__.py`

```python
"""Model subpackage."""
from kit_v1.model.dit import KlineDiT

__all__ = ["KlineDiT"]

```

---

### `kit_v1/model/adaln.py`

```python
"""Shared AdaLN trunk. Called twice (tgt with real t, ctx with t=0) with shared weights."""
from __future__ import annotations

from typing import Tuple

import torch
import torch.nn as nn
import torch.nn.functional as F


class SharedAdaLN(nn.Module):
    """h = silu(W1(t_emb + c_base)); returns c_mod = W2(h) and head_mod = W_head(h)."""

    def __init__(self, d: int) -> None:
        super().__init__()
        self.w1 = nn.Linear(d, d)
        self.w2 = nn.Linear(d, 6 * d)        # shift1, scale1, gate1, shift2, scale2, gate2
        self.w_head = nn.Linear(d, 2 * d)    # final shift, scale
        # zero init so blocks start as identity
        nn.init.zeros_(self.w2.weight)
        nn.init.zeros_(self.w2.bias)
        nn.init.zeros_(self.w_head.weight)
        nn.init.zeros_(self.w_head.bias)

    def forward(self, t_emb_vec: torch.Tensor,
                c_base: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        """t_emb_vec [B,d], c_base [B,d] -> (c_mod [B,6d], head_mod [B,2d])."""
        h = F.silu(self.w1(t_emb_vec + c_base))
        return self.w2(h), self.w_head(h)

```

---

### `kit_v1/model/attention.py`

```python
"""Bidirectional multi-head attention with QK-Norm and RoPE.

Backends (ModelConfig.attn_backend):
- "flash2": flash_attn varlen, needs CUDA sm80+ and flash-attn installed
- "sdpa": F.scaled_dot_product_attention
- "math": plain softmax attention
- "auto": flash2 if available, else sdpa
"""
from __future__ import annotations

import warnings
from typing import Optional

import torch
import torch.nn as nn
import torch.nn.functional as F

from kit_v1.model.norms import RMSNorm
from kit_v1.model.rope import RotaryEmbedding

# warn only once about the flash2 -> sdpa dtype fallback
_FLASH2_DTYPE_WARNED = False


def _flash_attn_available() -> bool:
    """Whether flash_attn can be imported."""
    try:
        import flash_attn  # noqa: F401
        return True
    except Exception:
        return False


def resolve_backend(requested: str) -> str:
    """Resolve the backend name. "auto" picks flash2 when usable, else sdpa."""
    if requested == "auto":
        if (_flash_attn_available() and torch.cuda.is_available()
                and torch.cuda.get_device_capability() >= (8, 0)):
            return "flash2"
        return "sdpa"
    if requested == "flash2":
        if not _flash_attn_available():
            raise RuntimeError(
                "attn_backend='flash2' but flash_attn is not installed; "
                "install flash-attn>=2 or use attn_backend='auto'/'sdpa'.")
        if not torch.cuda.is_available():
            raise RuntimeError(
                "attn_backend='flash2' requires a CUDA GPU (cuda is not available); "
                "use attn_backend='auto'/'sdpa'/'math' instead.")
        if torch.cuda.get_device_capability() < (8, 0):
            raise RuntimeError(
                "attn_backend='flash2' requires sm80+ (A100/H100); "
                f"current capability={torch.cuda.get_device_capability()}; "
                "on V100 etc. use attn_backend='auto'/'sdpa'.")
        return "flash2"
    if requested in ("sdpa", "math"):
        return requested
    raise ValueError(f"unknown attn_backend: {requested!r} (choose auto/flash2/sdpa/math)")


def _dense_attn_mask(pad_mask: torch.Tensor, seq_len: int) -> torch.Tensor:
    """pad_mask [B,S] bool (True=valid) -> attn_mask [B,1,S,S] bool (True=attend).

    The diagonal is always allowed so padded query rows don't become all -inf (NaN).
    """
    mask = pad_mask[:, None, None, :]                          # [B,1,1,S]
    eye = torch.eye(seq_len, dtype=torch.bool, device=pad_mask.device)
    return mask | eye[None, None, :, :]                        # [B,1,S,S]


class MultiheadAttention(nn.Module):
    """qkv projection -> QK-Norm -> RoPE -> attention -> output projection."""

    def __init__(self, d: int, n_heads: int, qk_norm: bool = True,
                 rope_theta: float = 10000.0, backend: str = "auto") -> None:
        super().__init__()
        if d % n_heads != 0:
            raise ValueError(f"d={d} is not divisible by n_heads={n_heads}")
        self.n_heads = n_heads
        self.head_dim = d // n_heads
        self.qkv = nn.Linear(d, 3 * d, bias=False)
        self.out_proj = nn.Linear(d, d, bias=False)
        # QK-Norm: RMSNorm over head_dim, weights shared across heads
        self.q_norm: Optional[RMSNorm] = RMSNorm(self.head_dim, affine=True) if qk_norm else None
        self.k_norm: Optional[RMSNorm] = RMSNorm(self.head_dim, affine=True) if qk_norm else None
        self.rope = RotaryEmbedding(self.head_dim, theta=rope_theta)
        self.backend = resolve_backend(backend)

    def forward(self, x: torch.Tensor, pad_mask: Optional[torch.Tensor] = None,
                positions: Optional[torch.Tensor] = None) -> torch.Tensor:
        """x [B,S,d]; pad_mask [B,S] bool (True=valid, None=all valid); positions [S] long."""
        B, S, d = x.shape
        qkv = self.qkv(x).view(B, S, 3, self.n_heads, self.head_dim)
        q, k, v = qkv.unbind(dim=2)                            # [B,S,H,Dh]
        q = q.transpose(1, 2)                                  # [B,H,S,Dh]
        k = k.transpose(1, 2)
        v = v.transpose(1, 2)
        if self.q_norm is not None:
            q = self.q_norm(q)
            k = self.k_norm(k)
        if positions is None:
            positions = torch.arange(S, device=x.device)
        q, k = self.rope.apply_rope(q, k, positions)

        if self.backend == "flash2":
            out = self._attn_flash2(q, k, v, pad_mask)
        elif self.backend == "sdpa":
            out = self._attn_sdpa(q, k, v, pad_mask)
        else:
            out = self._attn_math(q, k, v, pad_mask)

        out = out.transpose(1, 2).reshape(B, S, d)             # merge heads
        return self.out_proj(out)

    def _attn_sdpa(self, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor,
                   pad_mask: Optional[torch.Tensor]) -> torch.Tensor:
        attn_mask = None
        if pad_mask is not None:
            attn_mask = _dense_attn_mask(pad_mask, q.shape[2])
        return F.scaled_dot_product_attention(q, k, v, attn_mask=attn_mask)

    def _attn_math(self, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor,
                   pad_mask: Optional[torch.Tensor]) -> torch.Tensor:
        """Plain softmax(QK^T / sqrt(d)) @ V."""
        scale = self.head_dim ** -0.5
        scores = torch.matmul(q, k.transpose(-2, -1)) * scale  # [B,H,S,S]
        if pad_mask is not None:
            attn_mask = _dense_attn_mask(pad_mask, q.shape[2])
            scores = scores.masked_fill(~attn_mask, float("-inf"))
        attn = torch.softmax(scores.float(), dim=-1).to(q.dtype)
        return torch.matmul(attn, v)

    def _attn_flash2(self, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor,
                     pad_mask: Optional[torch.Tensor]) -> torch.Tensor:
        """flash_attn varlen path: unpad valid tokens, attend, repad."""
        # flash-attn only supports fp16/bf16; fall back to sdpa otherwise
        if q.dtype not in (torch.float16, torch.bfloat16):
            global _FLASH2_DTYPE_WARNED
            if not _FLASH2_DTYPE_WARNED:
                _FLASH2_DTYPE_WARNED = True
                warnings.warn(
                    "flash2 only supports fp16/bf16, current dtype="
                    f"{q.dtype}; falling back to sdpa this time (similar warnings will not repeat).",
                    RuntimeWarning, stacklevel=3)
            return self._attn_sdpa(q, k, v, pad_mask)
        try:
            from flash_attn import flash_attn_varlen_func
        except Exception as e:  # pragma: no cover
            raise RuntimeError(
                "flash2 backend requires flash-attn>=2, import failed: "
                f"{e!r}; use the sdpa/math backend instead.") from e

        B, H, S, Dh = q.shape
        if pad_mask is None:
            pad_mask = torch.ones(B, S, dtype=torch.bool, device=q.device)
        # [B,H,S,Dh] -> unpadded [total, H, Dh]
        q_ = q.transpose(1, 2).reshape(B * S, H, Dh)
        k_ = k.transpose(1, 2).reshape(B * S, H, Dh)
        v_ = v.transpose(1, 2).reshape(B * S, H, Dh)
        flat_mask = pad_mask.reshape(B * S)
        indices = flat_mask.nonzero(as_tuple=False).squeeze(-1)  # valid token indices
        q_u, k_u, v_u = q_[indices], k_[indices], v_[indices]
        seqlens = pad_mask.sum(dim=1, dtype=torch.int32)          # [B]
        cu_seqlens = F.pad(torch.cumsum(seqlens, dim=0, dtype=torch.int32), (1, 0))
        max_seqlen = int(seqlens.max().item())
        out_u = flash_attn_varlen_func(
            q_u, k_u, v_u,
            cu_seqlens_q=cu_seqlens, cu_seqlens_k=cu_seqlens,
            max_seqlen_q=max_seqlen, max_seqlen_k=max_seqlen,
            causal=False,  # bidirectional
        )
        # repad with zeros
        out = torch.zeros(B * S, H, Dh, dtype=out_u.dtype, device=out_u.device)
        out[indices] = out_u
        return out.view(B, S, H, Dh).transpose(1, 2)              # [B,H,S,Dh]

```

---

### `kit_v1/model/block.py`

```python
"""DiT block with per-role AdaLN modulation."""
from __future__ import annotations

from typing import Optional

import torch
import torch.nn as nn

from kit_v1.model.attention import MultiheadAttention
from kit_v1.model.norms import RMSNorm
from kit_v1.model.swiglu import SwiGLU


class DiTBlock(nn.Module):
    """One DiT block: attention + SwiGLU, modulated by shared AdaLN plus a per-layer bias."""

    def __init__(self, d: int, n_heads: int, ffn_hidden: int,
                 qk_norm: bool = True, rope_theta: float = 10000.0,
                 backend: str = "auto") -> None:
        super().__init__()
        self.norm1 = RMSNorm(d, affine=False)
        self.norm2 = RMSNorm(d, affine=False)
        self.attn = MultiheadAttention(d, n_heads, qk_norm=qk_norm,
                                       rope_theta=rope_theta, backend=backend)
        self.mlp = SwiGLU(d, ffn_hidden)
        self.bias_i = nn.Parameter(torch.zeros(6 * d))

    def forward(self, x: torch.Tensor, c_mod_ctx: torch.Tensor,
                c_mod_tgt: torch.Tensor, role: torch.Tensor,
                pad_mask: Optional[torch.Tensor],
                positions: torch.Tensor) -> torch.Tensor:
        """x [B,S,d]; c_mod_* [B,6d]; role [B,S] long (0=ctx, 1=tgt)."""
        # pick modulation per token by role: [B,S,6d]
        mod = torch.where(role.unsqueeze(-1) == 1,
                          c_mod_tgt.unsqueeze(1), c_mod_ctx.unsqueeze(1))
        mod = mod + self.bias_i
        shift1, scale1, gate1, shift2, scale2, gate2 = mod.chunk(6, dim=-1)

        h = self.norm1(x) * (1 + scale1) + shift1
        x = x + gate1 * self.attn(h, pad_mask=pad_mask, positions=positions)
        h = self.norm2(x) * (1 + scale2) + shift2
        x = x + gate2 * self.mlp(h)
        return x

```

---

### `kit_v1/model/dit.py`

```python
"""KlineDiT: single-stream DiT over [registers | context | target] tokens.

Global conditions modulate blocks through a shared AdaLN; per-bar calendar
features are added to the token embeddings.
"""
from __future__ import annotations

from typing import Dict, Optional, Tuple, Union

import torch
import torch.nn as nn
import torch.utils.checkpoint

from kit_v1.config import ModelConfig
from kit_v1.model.adaln import SharedAdaLN
from kit_v1.model.block import DiTBlock
from kit_v1.model.embeddings import (CalendarEmbed, CondEmbeddings,
                                        TimestepEmbedder, make_register_tokens,
                                        make_role_embedding)
from kit_v1.model.norms import RMSNorm


class KlineDiT(nn.Module):
    """v_pred = model(z, t, cond, Lh); outputs the velocity for the target segment only."""

    def __init__(self, cfg: ModelConfig) -> None:
        super().__init__()
        self.cfg = cfg
        d = cfg.d_model

        self.in_proj = nn.Linear(cfg.in_features, d)
        self.role_emb = make_role_embedding(d)
        self.register = make_register_tokens(cfg.n_registers, d)
        self.calendar = CalendarEmbed(d, cfg.clock_dim, cfg.sess_hidden,
                                      cfg.yday_dim)
        self.cond_emb = CondEmbeddings(d, cfg.market_slots, cfg.sector_slots,
                                       cfg.scale_slots, cfg.inst_vocab, cfg.inst_dim)
        self.t_emb = TimestepEmbedder(cfg.t_emb_dim, d)
        self.adaln = SharedAdaLN(d)
        self.blocks = nn.ModuleList([
            DiTBlock(d, cfg.n_heads, cfg.ffn_hidden, qk_norm=cfg.qk_norm,
                     rope_theta=cfg.rope_theta, backend=cfg.attn_backend)
            for _ in range(cfg.n_layers)
        ])
        # output head
        self.final_norm = RMSNorm(d, affine=False)
        self.head_bias = nn.Parameter(torch.zeros(2 * d))
        self.out_proj = nn.Linear(d, cfg.in_features)

        # Linear/Embedding: normal(0, 0.02), bias 0
        self.apply(self._init_weights)
        # re-zero AdaLN / output layers (apply() above overwrote them)
        self._zero_init()

    @staticmethod
    def _init_weights(m: nn.Module) -> None:
        if isinstance(m, nn.Linear):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)
            if m.bias is not None:
                nn.init.zeros_(m.bias)
        elif isinstance(m, nn.Embedding):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)

    def _zero_init(self) -> None:
        nn.init.zeros_(self.adaln.w2.weight)
        nn.init.zeros_(self.adaln.w2.bias)
        nn.init.zeros_(self.adaln.w_head.weight)
        nn.init.zeros_(self.adaln.w_head.bias)
        nn.init.zeros_(self.out_proj.weight)
        nn.init.zeros_(self.out_proj.bias)
        nn.init.zeros_(self.head_bias)
        for blk in self.blocks:
            nn.init.zeros_(blk.bias_i)

    def forward(
        self,
        z: torch.Tensor,
        t: torch.Tensor,
        cond: Dict[str, torch.Tensor],
        Lh: int,
        return_aux: bool = False,
    ) -> Union[torch.Tensor, Tuple[torch.Tensor, Dict[str, torch.Tensor]]]:
        """z [B,L,F] (clean ctx + noisy tgt); t [B] float in [0,1]; Lh = target length.

        cond: clock [B,L,16], sess [B,L,2], yday [B,L,8] float;
        dow/event/month [B,L] long; market/sector/inst/scale [B] long;
        pad_mask [B,L] bool (True=valid, optional).
        Returns v_pred [B,Lh,F] (plus intermediate modulations if return_aux).
        """
        B, L, _ = z.shape
        Lc = L - Lh
        n_reg = self.cfg.n_registers
        device = z.device

        pad_mask: Optional[torch.Tensor] = cond.get("pad_mask")
        if pad_mask is None:
            pad_mask = torch.ones(B, L, dtype=torch.bool, device=device)

        role_tok = torch.cat([
            torch.zeros(Lc, dtype=torch.long, device=device),
            torch.ones(Lh, dtype=torch.long, device=device),
        ]).unsqueeze(0).expand(B, -1)                                   # [B,L]

        tok = (self.in_proj(z) + self.role_emb(role_tok)
               + self.calendar(cond["clock"], cond["sess"],
                               cond["dow"], cond["event"],
                               cond["month"], cond["yday"]))            # [B,L,d]

        reg = self.register.unsqueeze(0).expand(B, -1, -1)              # [B,n_reg,d]
        x = torch.cat([reg, tok], dim=1)                                # [B,n_reg+L,d]
        full_role = torch.cat([
            torch.zeros(B, n_reg, dtype=torch.long, device=device), role_tok,
        ], dim=1)                                                       # [B,n_reg+L]
        full_pad = torch.cat([
            torch.ones(B, n_reg, dtype=torch.bool, device=device), pad_mask,
        ], dim=1)                                                       # [B,n_reg+L]
        positions = torch.arange(n_reg + L, device=device)              # RoPE uses assembled indices

        c_base = self.cond_emb(cond["market"], cond["sector"],
                               cond["inst"], cond["scale"])             # [B,d]
        c_mod_tgt, head_mod = self.adaln(self.t_emb(t), c_base)
        c_mod_ctx, _ = self.adaln(self.t_emb(torch.zeros_like(t)), c_base)

        for blk in self.blocks:
            if self.cfg.use_activation_checkpointing and self.training:
                x = torch.utils.checkpoint.checkpoint(
                    blk, x, c_mod_ctx, c_mod_tgt, full_role, full_pad, positions,
                    use_reentrant=False)
            else:
                x = blk(x, c_mod_ctx, c_mod_tgt, full_role, full_pad, positions)

        x_tgt = x[:, n_reg + Lc:, :]                                    # [B,Lh,d]
        shift_f, scale_f = (head_mod + self.head_bias).chunk(2, dim=-1)  # each [B,d]
        h = (self.final_norm(x_tgt) * (1 + scale_f.unsqueeze(1))
             + shift_f.unsqueeze(1))
        v_pred = self.out_proj(h)                                       # [B,Lh,F]

        if return_aux:
            return v_pred, {"c_mod_ctx": c_mod_ctx, "c_mod_tgt": c_mod_tgt,
                            "head_mod": head_mod, "c_base": c_base}
        return v_pred

    def count_params(self, trainable_only: bool = False) -> int:
        return sum(p.numel() for p in self.parameters()
                   if (p.requires_grad or not trainable_only))

```

---

### `kit_v1/model/embeddings.py`

```python
"""Condition embeddings: global identity, timestep, and per-bar calendar."""
from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F


class TimestepEmbedder(nn.Module):
    """Embeds flow time t in [0,1]: sinusoidal(t*1000) -> Linear -> SiLU -> Linear."""

    def __init__(self, t_emb_dim: int, d: int) -> None:
        super().__init__()
        self.t_emb_dim = t_emb_dim
        self.fc1 = nn.Linear(t_emb_dim, d)
        self.fc2 = nn.Linear(d, d)

    @staticmethod
    def sinusoidal(t: torch.Tensor, dim: int, max_period: float = 10000.0) -> torch.Tensor:
        """t [B] -> [B, dim] sinusoidal features."""
        half = dim // 2
        freqs = torch.exp(
            -math.log(max_period)
            * torch.arange(half, dtype=torch.float32, device=t.device) / half)
        args = t.float()[:, None] * freqs[None, :]
        return torch.cat([torch.cos(args), torch.sin(args)], dim=-1)

    def forward(self, t: torch.Tensor) -> torch.Tensor:
        """t [B] in [0,1] -> [B, d]."""
        emb = self.sinusoidal(t * 1000.0, self.t_emb_dim).to(self.fc1.weight.dtype)
        return self.fc2(F.silu(self.fc1(emb)))


class CondEmbeddings(nn.Module):
    """Global identity condition: market + sector + proj(instrument) + scale -> [B, d].

    Slot 0 is the learnable unknown/null entry (no padding_idx).
    """

    def __init__(self, d: int, market_slots: int, sector_slots: int,
                 scale_slots: int, inst_vocab: int, inst_dim: int) -> None:
        super().__init__()
        self.market = nn.Embedding(market_slots, d)
        self.sector = nn.Embedding(sector_slots, d)
        self.scale = nn.Embedding(scale_slots, d)
        self.inst = nn.Embedding(inst_vocab, inst_dim)       # low-rank instrument table
        self.inst_proj = nn.Linear(inst_dim, d, bias=False)  # project to d

    def forward(self, market: torch.Tensor, sector: torch.Tensor,
                inst: torch.Tensor, scale: torch.Tensor) -> torch.Tensor:
        """Four [B] long tensors -> c_base [B, d]."""
        return (self.market(market) + self.sector(sector)
                + self.inst_proj(self.inst(inst)) + self.scale(scale))


class CalendarEmbed(nn.Module):
    """Per-bar calendar embedding [B, L, d], added to token embeddings (never noised)."""

    def __init__(self, d: int, clock_dim: int, sess_hidden: int,
                 yday_dim: int = 8) -> None:
        super().__init__()
        # time of day (Fourier features)
        self.clock_proj = nn.Linear(clock_dim, d)
        # relative position within the session
        self.sess_fc1 = nn.Linear(2, sess_hidden)
        self.sess_fc2 = nn.Linear(sess_hidden, d)
        # day of week
        self.dow = nn.Embedding(7, d)
        # special event (0 = normal)
        self.event = nn.Embedding(3, d)
        # month (0 = January)
        self.month = nn.Embedding(12, d)
        # day of year (low-order Fourier features)
        self.yday_proj = nn.Linear(yday_dim, d)

    def forward(self, clock: torch.Tensor, sess: torch.Tensor,
                dow: torch.Tensor, event: torch.Tensor,
                month: torch.Tensor, yday: torch.Tensor) -> torch.Tensor:
        """clock [B,L,16], sess [B,L,2], yday [B,L,8] float; dow/event/month [B,L] long -> [B,L,d]."""
        return (self.clock_proj(clock)
                + self.sess_fc2(F.silu(self.sess_fc1(sess)))
                + self.dow(dow) + self.event(event)
                + self.month(month) + self.yday_proj(yday))


def make_role_embedding(d: int) -> nn.Embedding:
    """Role embedding: 0 = ctx, 1 = tgt."""
    return nn.Embedding(2, d)


def make_register_tokens(n_registers: int, d: int) -> nn.Parameter:
    """Learnable register tokens [n_registers, d]."""
    p = nn.Parameter(torch.empty(n_registers, d))
    nn.init.normal_(p, mean=0.0, std=0.02)
    return p

```

---

### `kit_v1/model/norms.py`

```python
"""RMSNorm."""
from __future__ import annotations

import torch
import torch.nn as nn


class RMSNorm(nn.Module):
    """RMSNorm computed in fp32, cast back to the input dtype.

    affine=False where AdaLN supplies scale/shift; affine=True for QK-Norm.
    """

    def __init__(self, dim: int, affine: bool = True, eps: float = 1e-6) -> None:
        super().__init__()
        self.eps = eps
        self.affine = affine
        if affine:
            self.weight = nn.Parameter(torch.ones(dim))
        else:
            self.register_parameter("weight", None)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        dtype = x.dtype
        xf = x.float()
        out = xf * torch.rsqrt(xf.pow(2).mean(dim=-1, keepdim=True) + self.eps)
        if self.affine:
            out = out * self.weight.float()
        return out.to(dtype)

```

---

### `kit_v1/model/rope.py`

```python
"""1D rotary position embedding (LLaMA-style rotate_half, fp32 cos/sin cache)."""
from __future__ import annotations

from typing import Tuple

import torch
import torch.nn as nn


def _rotate_half(x: torch.Tensor) -> torch.Tensor:
    """(x1, x2) -> (-x2, x1)."""
    half = x.shape[-1] // 2
    x1, x2 = x[..., :half], x[..., half:]
    return torch.cat((-x2, x1), dim=-1)


class RotaryEmbedding(nn.Module):
    """Applies RoPE to q/k. positions are token indices in the assembled sequence."""

    def __init__(self, head_dim: int, theta: float = 10000.0,
                 max_positions: int = 4096) -> None:
        super().__init__()
        if head_dim % 2 != 0:
            raise ValueError(f"head_dim must be even, got {head_dim}")
        self.head_dim = head_dim
        self.theta = theta
        cos, sin = self._build(max_positions)
        # non-persistent: not saved in state_dict
        self.register_buffer("cos_cached", cos, persistent=False)
        self.register_buffer("sin_cached", sin, persistent=False)

    def _build(self, n: int) -> Tuple[torch.Tensor, torch.Tensor]:
        inv_freq = 1.0 / (self.theta ** (
            torch.arange(0, self.head_dim, 2, dtype=torch.float32) / self.head_dim))
        pos = torch.arange(n, dtype=torch.float32)
        freqs = torch.outer(pos, inv_freq)                     # [n, d/2]
        emb = torch.cat((freqs, freqs), dim=-1)                # [n, d]
        return emb.cos(), emb.sin()

    def _ensure(self, max_pos: int, device: torch.device) -> None:
        if max_pos > self.cos_cached.shape[0]:
            cos, sin = self._build(max_pos)
            self.cos_cached = cos.to(device)
            self.sin_cached = sin.to(device)

    def apply_rope(self, q: torch.Tensor, k: torch.Tensor,
                   positions: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        """q/k [B,H,S,Dh]; positions [S] long."""
        self._ensure(int(positions.max().item()) + 1 if positions.numel() else 0,
                     q.device)
        cos = self.cos_cached.to(q.device)[positions]          # [S, Dh] fp32
        sin = self.sin_cached.to(q.device)[positions]
        cos = cos[None, None, :, :]                            # [1,1,S,Dh]
        sin = sin[None, None, :, :]
        qf, kf = q.float(), k.float()
        q_out = qf * cos + _rotate_half(qf) * sin
        k_out = kf * cos + _rotate_half(kf) * sin
        return q_out.to(q.dtype), k_out.to(k.dtype)

    forward = apply_rope

```

---

### `kit_v1/model/swiglu.py`

```python
"""SwiGLU feed-forward."""
from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F


class SwiGLU(nn.Module):
    """w2(silu(w1 x) * w3 x), all Linear layers without bias."""

    def __init__(self, d: int, hidden: int) -> None:
        super().__init__()
        self.w1 = nn.Linear(d, hidden, bias=False)   # gate
        self.w3 = nn.Linear(d, hidden, bias=False)   # value
        self.w2 = nn.Linear(hidden, d, bias=False)   # output

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.w2(F.silu(self.w1(x)) * self.w3(x))

```

---

### `kit_v1/train/README.md`

```markdown
# kit_v1/train/

TBD. Training code will be released here.

```

---

### `results/backtest_results/summary_top10.csv`

```text
scale,windows,start,end,net,no_costs,no_limit_filter,mean_100,median_100,csi500,max_drawdown,two_way_turnover_per_window,top_limit_up_share,stuck_per_window

1m,62,2026-01-05,2026-04-10,-0.0631,0.1299,0.0924,0.0101,-0.1370,0.0416,-0.1519,1.9527,0.0677,0.0000

5m,31,2026-01-05,2026-04-10,0.4220,0.5334,0.6751,0.0176,-0.1401,0.0416,-0.0521,2.0411,0.1226,0.0000

15m,15,2026-01-05,2026-04-08,0.4234,0.4736,0.4234,0.0205,-0.0784,0.0384,-0.0585,1.8441,0.0000,0.0000

30m,12,2026-01-05,2026-04-08,0.2826,0.3191,0.2896,0.0201,-0.0636,0.0384,-0.0849,1.7713,0.0333,0.0000

1h,12,2026-01-05,2026-04-08,0.4887,0.5321,0.4576,0.0201,-0.0636,0.0384,-0.0142,1.9071,0.0167,0.0833

# ⚠️  Preview — showing 5 of 7 data rows (2 rows hidden).
```

---

### `results/infer_for_eval/README.md`

```markdown
# results/infer_for_eval/

Generated on eval; You can re-run full IC/RanIC to here, contents are git-ignored.

```

---
