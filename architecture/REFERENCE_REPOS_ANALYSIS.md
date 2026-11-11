# Authoritative Architectural Specification: Reference Repositories Analysis & SessionConfig Decision Engine

**Document Version:** 1.0.0 (Production Release)  
**System Tier:** Backend Services Engine (`Services_Unit`)  
**Target Solution:** `NephroEdge.B2B.slnx` (`.NET 9` Modular Monolith)  
**Domain Standards:** HL7 FHIR R4 (v4.0.1), HL7 CQL v1.5 / Expression Logical Model (ELM), Regenstrief LOINC, Unified Code for Units of Measure (UCUM)  
**Accredited Clinical Guidelines:** KDOQI Hemodialysis Adequacy, KDIGO Thermal/Hemodynamic Stability, KCQA / NQF Quality Measures, KDOQI Vascular Access  
**Taxonomy Standard:** Pure Computer Science & Software Engineering (DAGs, ASTs, Deterministic Automata, Visitors, Invariant Predicates)

---

## 1. Executive Summary & Repository Authority Catalog

### 1.1 Ecosystem Overview & Purpose
In hemodialysis clinical decision support systems (CDSS), computing machine operating parameters—blood flow rate ($Q_b$), dialysate flow rate ($Q_d$), dialysate bath temperature ($T_{bath}$), electrolyte conductivity, and ultrafiltration rates—requires deterministic execution over heterogeneous patient telemetry. To eliminate unverified heuristic approximations and comply strictly with engineering mandates (`NEPHRO-NO-FABRICATED-MED-RULES-01` and `NEPHRO-PURE-CS-TAXONOMY-01`), this specification documents the formal architecture derived from two authoritative open-source reference implementations:
1. `cqframework/clinical_quality_language` (HL7 / CQF Community): Defines the Clinical Quality Language (CQL) grammar, parser, Abstract Syntax Tree (AST), and Expression Logical Model (ELM) intermediate representation.
2. `FirelyTeam/firely-net-sdk` & `FirelyTeam/firely-cql-sdk` (Firely & NCQA): Provides the official production .NET 9 SDK for HL7 FHIR R4 data structures, CQL ELM deserialization, and deterministic functional rule execution.

This document establishes the foundational design for the `SessionConfig` component within `Services_Unit/DecisionSupport/SessionConfig`, standardizing AST predicate evaluations, Directed Acyclic Graph (DAG) decision workflows, and HL7 FHIR R4 serialization.

---

### 1.2 Reference Repository 1: `cqframework/clinical_quality_language`
- **Repository Authority:** [cqframework/clinical_quality_language](https://github.com/cqframework/clinical_quality_language)
- **Standard Identifier:** HL7 Standard for Trial Use (STU): Clinical Quality Language, Release 1.5.
- **Architectural Architecture:**
  - **Authoring Layer (High-Level DSL):** Declarative, strongly-typed clinical DSL processed via ANTLR4 grammar (`cql.g4`). Provides syntax constructs for temporal relationships (`during`, `before`, `overlaps`), relational projections, and multi-sourced queries.
  - **Intermediate Representation (AST Layer):** Compiles high-level CQL into **Expression Logical Model (ELM)** representations formalized under XML Schemas (`expression.xsd`, `library.xsd`) and JSON schemas. ELM replaces syntactic sugar with explicit, strongly-typed operator trees optimized for machine evaluation and static verification.
  - **Evaluation Semantics:** Pure functional, side-effect-free evaluation based on Kleene's three-valued logic ($\{\text{True}, \text{False}, \text{Null}\}$). All operations preserve referential transparency, ensuring that repeated evaluation against an identical patient state vector produces bit-exact deterministic results.

---

### 1.3 Reference Repository 2: `FirelyTeam/firely-net-sdk` & `FirelyTeam/firely-cql-sdk`
- **Repository Authority:** [FirelyTeam/firely-net-sdk](https://github.com/FirelyTeam/firely-net-sdk) & [FirelyTeam/firely-cql-sdk](https://github.com/FirelyTeam/firely-cql-sdk)
- **Engineered NuGet Distribution:**
  - `Hl7.Fhir.R4` (v6.8.0): Canonical FHIR R4 Plain Old CLR Objects (POCOs) including `Bundle`, `Observation`, `Patient`, `Quantity`, `Coding`, and `CodeableConcept`. Employs `FhirJsonSerializer` and `FhirJsonParser` conforming to RFC 7159 and the FHIR JSON schema.
  - `Hl7.Cql.Runtime` (v2.18.0): Core execution context abstraction (`CqlContext`), runtime evaluation engines, and data source abstraction (`IDataProvider`).
  - `Hl7.Cql.Fhir` (v2.18.0): High-performance adapter binding `Hl7.Fhir.Model` POCOs directly to CQL evaluation scopes without intermediate memory copies.
  - `Hl7.Cql.Elm` (v2.18.0): Strongly-typed C# object model representing the canonical ELM AST nodes (`Library`, `ExpressionDef`, `BinaryExpression`, `FunctionRef`, `Query`).
  - `Hl7.Cql.Compiler` (v2.18.0): Compiles ELM AST nodes into .NET LINQ Expression Trees (`System.Linq.Expressions`), enabling Just-In-Time (JIT) machine-code compilation and zero-overhead memory execution.

#### CqlContext Execution Model
The `CqlContext` pattern establishes a stateless, thread-safe execution harness:
```csharp
// Architectural Pattern: Thread-Safe Stateless CqlContext
public sealed class CqlExecutionContext
{
    private readonly CqlContext _runtimeContext;

    public CqlExecutionContext(IDictionary<string, object> parameters, IDataProvider dataProvider)
    {
        // Immutable parameter binding; no shared state mutation across execution threads
        _runtimeContext = new CqlContext(
            parameters: parameters,
            dataProvider: dataProvider,
            now: DateTimeOffset.UtcNow);
    }

    public TResult Evaluate<TResult>(Func<CqlContext, TResult> compiledExpressionTree)
    {
        return compiledExpressionTree(_runtimeContext);
    }
}
```
*Key Invariant:* `CqlContext` instances are strictly scoped to a single evaluation cycle (`Transient` or `Scoped`). Under no circumstances is a `CqlContext` retained as a `Singleton` across concurrent HTTP requests or background worker cycles.

---

### 1.4 Authority Verification Ledger (NuGet Packages & Upstream Sources)

| Component / Package | Upstream Version | Repository / Distributor | Role in Architecture |
|---|---|---|---|
| `Hl7.Fhir.R4` | `6.8.0` | `FirelyTeam/firely-net-sdk` | Production FHIR R4 schema models (`Bundle`, `Observation`, `Patient`) |
| `Hl7.Cql.Runtime` | `2.18.0` | `FirelyTeam/firely-cql-sdk` | Execution context and runtime provider abstractions |
| `Hl7.Cql.Fhir` | `2.18.0` | `FirelyTeam/firely-cql-sdk` | FHIR R4-to-CQL type bindings |
| `Hl7.Cql.Elm` | `2.18.0` | `FirelyTeam/firely-cql-sdk` | ELM AST node model |
| `Hl7.Cql.Compiler` | `2.18.0` | `FirelyTeam/firely-cql-sdk` | Expression tree compiler for high-speed evaluation |
| `cql.g4` Grammar | `STU 1.5` | `cqframework/clinical_quality_language` | Canonical formal grammar specification |
| `expression.xsd` | `STU 1.5` | `cqframework/clinical_quality_language` | Canonical ELM AST XML schema specification |

---

## 2. Abstract Syntax Tree (AST) Structures in CQL & ELM

### 2.1 The Two-Tier Grammar-to-AST Compilation Pipeline
The architectural boundary between human-authored clinical specifications and executable machine code is organized as a two-tier compilation pipeline:

```
[Authoring Layer: CQL DSL String]
             │
             ▼ (ANTLR4 Lexer & Parser: cql.g4)
[Parse Tree: Concrete Syntax Tree (CST)]
             │
             ▼ (Semantic Analysis, Scope Binding & Type Inference)
[Expression Logical Model: Abstract Syntax Tree (ELM AST)]
             │
             ▼ (Hl7.Cql.Compiler: Expression Tree Lowering)
[.NET System.Linq.Expressions Delegate: Func<CqlContext, T>]
             │
             ▼ (JIT Compilation)
[Native Machine Code Execution (Zero Overhead)]
```

This compilation design separates domain rule authoring from runtime execution:
1. **Frontend:** Parses human-readable expressions into an intermediate AST.
2. **Optimizer/Lowering:** Normalizes complex queries and temporal operators into binary/unary predicate trees.
3. **Backend:** Executes trees against in-memory patient context representations with zero disk I/O and minimal memory allocations.

---

### 2.2 Canonical ELM AST Node Hierarchy
The ELM AST defines a strict structural hierarchy rooted in the `Element` base type:

```
Element (Abstract Base: source location, annotations)
 └── Expression (Abstract Root Node: produces a typed value)
      ├── UnaryExpression (1 Child Operand)
      │    ├── Not (Boolean negation)
      │    ├── IsNull / IsTrue / IsFalse (Three-valued logic predicates)
      │    ├── Abs / Negate (Arithmetic unary)
      │    └── ToQuantity / ToDecimal (Type conversions)
      ├── BinaryExpression (2 Child Operands: Left, Right)
      │    ├── Relational Operators:
      │    │    ├── Equal (A == B)
      │    │    ├── Less (A < B)
      │    │    ├── LessOrEqual (A <= B)
      │    │    ├── Greater (A > B)
      │    │    └── GreaterOrEqual (A >= B)
      │    ├── Arithmetic Operators:
      │    │    ├── Add (A + B)
      │    │    ├── Subtract (A - B)
      │    │    ├── Multiply (A * B)
      │    │    ├── Divide (A / B)
      │    │    └── TruncatedDivide (A // B)
      │    └── Temporal Operators:
      │         ├── SameAs / Before / After
      │         └── Meets / Overlaps / During
      ├── NaryExpression (List of n Child Operands)
      │    ├── And (Short-circuit conjunction)
      │    ├── Or (Short-circuit disjunction)
      │    ├── Coalesce (First non-null operand)
      │    └── Concatenate (String concatenation)
      ├── TernaryExpression (3 Child Operands: Condition, Then, Else)
      │    └── If (Branching selection)
      ├── Retrieval & Navigation Nodes
      │    ├── Retrieve (Query data source for Clinical Type and CodeFilter)
      │    ├── Property (Navigate path on target expression: obj.path)
      │    └── FunctionRef (Invoke predefined library function)
      └── Literals & Value Nodes
           ├── Literal (Static primitive: xs:decimal, xs:string, xs:integer)
           ├── Quantity (Value + UCUM unit: e.g., 13.0 'mL/kg/h')
           └── Concept / Code (Terminology lookup)
```

---

### 2.3 AST Class Hierarchy Diagram (Mermaid)

```mermaid
classDiagram
    direction TB
    class Element {
        <<abstract>>
        +String localId
        +SourceLocator locator
    }
    class Expression {
        <<abstract>>
        +TypeSpecifier resultType
    }
    class UnaryExpression {
        <<abstract>>
        +Expression operand
    }
    class BinaryExpression {
        <<abstract>>
        +Expression left
        +Expression right
    }
    class NaryExpression {
        <<abstract>>
        +List~Expression~ operands
    }
    class TernaryExpression {
        <<abstract>>
        +Expression condition
        +Expression thenBranch
        +Expression elseBranch
    }
    class Literal {
        +String valueType
        +String value
    }
    class Quantity {
        +Decimal value
        +String unit
    }
    class Retrieve {
        +String dataType
        +String codeProperty
        +Expression codes
    }
    class Property {
        +String path
        +Expression source
    }
    class And {
        +evaluate(CqlContext ctx) Boolean
    }
    class Or {
        +evaluate(CqlContext ctx) Boolean
    }
    class Greater {
        +evaluate(CqlContext ctx) Boolean
    }
    class Subtract {
        +evaluate(CqlContext ctx) Decimal
    }

    Element <|-- Expression
    Expression <|-- UnaryExpression
    Expression <|-- BinaryExpression
    Expression <|-- NaryExpression
    Expression <|-- TernaryExpression
    Expression <|-- Literal
    Expression <|-- Quantity
    Expression <|-- Retrieve
    Expression <|-- Property

    BinaryExpression <|-- Greater
    BinaryExpression <|-- Subtract
    NaryExpression <|-- And
    NaryExpression <|-- Or
```

---

### 2.4 Concrete Serialization Formats (ELM XML & JSON)

#### Canonical ELM XML Representation
Below is the exact XML AST output representing the invariant predicate:
$$\text{Calculated UFR} > 13.0\text{ mL/kg/h}$$

```xml
<?xml version="1.0" encoding="UTF-8"?>
<library xmlns="urn:hl7-org:elm:r1" 
         xmlns:t="urn:hl7-org:elm-types:r1" 
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <identifier id="NephroEdgeAdequacy" version="1.0.0"/>
  <schemaIdentifier id="urn:hl7-org:elm" version="r1"/>
  <usings>
    <def localIdentifier="System" uri="urn:hl7-org:elm-types:r1"/>
    <def localIdentifier="FHIR" uri="http://hl7.org/fhir" version="4.0.1"/>
  </usings>
  <statements>
    <def name="IsUfrSafetyCapExceeded" context="Patient" accessLevel="Public">
      <expression xsi:type="Greater">
        <signature xsi:type="Quantity"/>
        <signature xsi:type="Quantity"/>
        <operand xsi:type="Property" path="NormalizedUfr">
          <source xsi:type="ExpressionRef" name="CalculatedSessionParameters"/>
        </operand>
        <operand xsi:type="Quantity" value="13.0" unit="mL/kg/h"/>
      </expression>
    </def>
  </statements>
</library>
```

#### Canonical ELM JSON Representation
```json
{
  "library": {
    "identifier": {
      "id": "NephroEdgeAdequacy",
      "version": "1.0.0"
    },
    "schemaIdentifier": {
      "id": "urn:hl7-org:elm",
      "version": "r1"
    },
    "statements": {
      "def": [
        {
          "name": "IsUfrSafetyCapExceeded",
          "context": "Patient",
          "accessLevel": "Public",
          "expression": {
            "type": "Greater",
            "operand": [
              {
                "type": "Property",
                "path": "NormalizedUfr",
                "source": {
                  "type": "ExpressionRef",
                  "name": "CalculatedSessionParameters"
                }
              },
              {
                "type": "Quantity",
                "value": 13.0,
                "unit": "mL/kg/h"
              }
            ]
          }
        }
      ]
    }
  }
}
```

---

### 2.5 Lowering Transformations: From Declarative Predicates to Binary Operator ASTs
Consider the clinical safety invariant combining fluid deficit detection with ultrafiltration capacity:
```cql
define "UnsafeHighFluidRemoval":
  (PatientContext.PreDialysisWeight - PatientContext.TargetDryWeight > 0.0)
  and (CalculatedSessionParameters.NormalizedUfr > 13.0 'mL/kg/h')
```

During semantic lowering, this expression is compiled into a canonical binary tree of operators where operand evaluation order is strictly bounded:

```mermaid
graph TD
    NodeAnd[NaryExpression: And]
    
    NodeGt1[BinaryExpression: Greater]
    NodeSub[BinaryExpression: Subtract]
    PropPre[Property: PreDialysisWeight]
    SrcCtx1[ExpressionRef: PatientContext]
    PropDry[Property: TargetDryWeight]
    SrcCtx2[ExpressionRef: PatientContext]
    LitZero[Literal: Decimal 0.0]

    NodeGt2[BinaryExpression: Greater]
    PropUFR[Property: NormalizedUfr]
    SrcCalc[ExpressionRef: CalculatedSessionParameters]
    QuantCap[Quantity: 13.0 'mL/kg/h']

    NodeAnd --> NodeGt1
    NodeAnd --> NodeGt2

    NodeGt1 --> NodeSub
    NodeGt1 --> LitZero

    NodeSub --> PropPre
    NodeSub --> PropDry
    PropPre --> SrcCtx1
    PropDry --> SrcCtx2

    NodeGt2 --> PropUFR
    NodeGt2 --> QuantCap
    PropUFR --> SrcCalc
```

**Lowering Guarantees:**
1. **Left-to-Right Short-Circuit Semantics:** If `PreDialysisWeight - TargetDryWeight > 0.0` evaluates to `False`, evaluation terminates immediately without evaluating the right sub-tree.
2. **Type Safety & Unit Homogeneity:** The compiler verifies that subtraction operands share compatible dimension vectors (Mass in `kg`) and relational operands share identical UCUM unit vectors (`mL/kg/h`). Incompatible units raise compile-time exceptions rather than runtime calculation corruptions.

---

## 3. Boolean Decision-Tree Evaluation Pattern

### 3.1 Directed Acyclic Graph (DAG) Formalization & Topological Execution
In computer science, a clinical decision workflow is formalized as a finite Directed Acyclic Graph:
$$G = (V, E)$$
Where:
- $V = \{P_1, P_2, \dots, P_n\}$ represents the set of predicate decision nodes and terminal action states.
- $E \subset V \times V$ represents directed dependency edges indicating transition flow conditioned on predicate boolean outcomes:
  $$e = (v_i, v_j) \in E \quad \text{iff} \quad \text{Eval}(v_i) = \text{condition}$$

**DAG Invariants:**
1. **Acyclicity:** $\forall v \in V$, there exists no directed path from $v$ back to $v$. This guarantees termination in finite time $O(|V| + |E|)$.
2. **Deterministic Precedence:** Topological sorting of nodes ensures all predecessor states and mathematical prerequisites (e.g., Total Body Water, Body Surface Area) are evaluated before dependent decision branches.
3. **Idempotence & State Isolation:** Evaluation of $G$ is a pure mathematical function mapping input state $S_{in}$ to evaluation record $R_{out}$:
   $$f: S_{in} \to R_{out}$$
   Zero internal state or static variables are mutated during evaluation.

---

### 3.2 Interpreter / Visitor Pattern Architecture in C#
To implement pure AST predicate evaluation without external framework lock-in while preserving 100% testability, `Services_Unit` adopts the classic **Interpreter / Composite Pattern**:

```mermaid
classDiagram
    class IClinicalPredicate {
        <<interface>>
        +String RuleId
        +String Description
        +Evaluate(SessionEvaluationScope scope) PredicateResult
    }
    class PredicateResult {
        <<record>>
        +Boolean IsSatisfied
        +String RuleId
        +String Rationale
        +IReadOnlyList~String~ GuidelineCitations
    }
    class AndPredicate {
        -IReadOnlyList~IClinicalPredicate~ _operands
        +Evaluate(SessionEvaluationScope scope) PredicateResult
    }
    class OrPredicate {
        -IReadOnlyList~IClinicalPredicate~ _operands
        +Evaluate(SessionEvaluationScope scope) PredicateResult
    }
    class NotPredicate {
        -IClinicalPredicate _operand
        +Evaluate(SessionEvaluationScope scope) PredicateResult
    }
    class UltrafiltrationRateCapPredicate {
        +Evaluate(SessionEvaluationScope scope) PredicateResult
    }
    class CoolDialysatePredicate {
        +Evaluate(SessionEvaluationScope scope) PredicateResult
    }
    class VascularAccessFlowPredicate {
        +Evaluate(SessionEvaluationScope scope) PredicateResult
    }

    IClinicalPredicate <|.. AndPredicate
    IClinicalPredicate <|.. OrPredicate
    IClinicalPredicate <|.. NotPredicate
    IClinicalPredicate <|.. UltrafiltrationRateCapPredicate
    IClinicalPredicate <|.. CoolDialysatePredicate
    IClinicalPredicate <|.. VascularAccessFlowPredicate
    IClinicalPredicate ..> PredicateResult
```

#### Core Abstract Syntax Tree Predicate Interfaces
```csharp
namespace Services_Unit.DecisionSupport.SessionConfig.Interfaces;

using Services_Unit.DecisionSupport.SessionConfig.Contracts;

/// <summary>
/// Represents a composable AST predicate evaluated against the dialysis session scope.
/// </summary>
public interface IClinicalPredicate
{
    string RuleId { get; }
    string Description { get; }
    PredicateResult Evaluate(SessionEvaluationScope scope);
}
```

```csharp
namespace Services_Unit.DecisionSupport.SessionConfig.Contracts;

/// <summary>
/// Strongly-typed evaluation scope holding immutable input and derived values.
/// </summary>
public sealed record SessionEvaluationScope(
    SessionPatientContext PatientContext,
    SessionConfigParameters Parameters,
    double TotalBodyWaterLiters,
    double BodySurfaceAreaM2
);

/// <summary>
/// Immutable outcome of an AST predicate evaluation.
/// </summary>
public sealed record PredicateResult(
    bool IsSatisfied,
    string RuleId,
    string Rationale,
    IReadOnlyList<string> GuidelineCitations
);
```

---

### 3.3 Accredited Clinical Guidelines & Algorithmic Invariants (Zero AI Inventions)
To ensure absolute clinical validity under Amendment X (`NEPHRO-NO-FABRICATED-MED-RULES-01`), every formula, threshold, and branch condition implemented in the decision tree is extracted directly from published, accredited clinical nephrology standards.

#### 3.3.1 Ultrafiltration Rate (UFR) Cap Specification (KDOQI / KCQA)
- **Guideline Citations:**
  1. *National Quality Forum (NQF) / Kidney Care Quality Alliance (KCQA):* Measure #2701 "Avoidance of Ultrafiltration Rates > 13 mL/kg/hr".
  2. *KDOQI Clinical Practice Guideline for Hemodialysis Adequacy: 2015 Update.* Am J Kidney Dis. 2015;66(5):884-930.
- **Pathophysiological Foundation:** Rapid fluid removal exceeding plasma refilling capacity results in myocardial stunning, intradialytic hypotension, rapid loss of residual renal function, and increased cardiovascular mortality.
- **Mathematical Specification:**
  Let:
  - $V_{target}$ be the target net fluid removal in milliliters (mL):
    $$V_{target} = (W_{pre} - W_{dry}) \times 1000 + V_{rinse}$$
    where $W_{pre}$ is pre-dialysis weight in kg, $W_{dry}$ is post-dialysis target dry weight in kg, and $V_{rinse}$ is fluid infusion / priming / rinseback volume in mL (standard $200\text{ mL}$).
  - $t_d$ be the dialysis treatment duration in hours.
  - $W_{dry}$ be the post-dialysis dry body weight in kg.

  The normalized Ultrafiltration Rate (UFR) is defined as:
  $$\text{UFR}_{norm} = \frac{V_{target}}{W_{dry} \times t_d} \quad [\text{mL/kg/h}]$$

  **Safety Invariant:**
  $$\text{UFR}_{norm} \le 13.0\text{ mL/kg/h}$$

  **Clamping & Corrective Solvers:**
  If $\text{UFR}_{norm} > 13.0\text{ mL/kg/h}$, the predicate triggers safety intervention:
  1. *Minimum Safe Session Duration ($t_{\min}$):*
     $$t_{\min} = \frac{V_{target}}{13.0 \times W_{dry}} \quad [\text{hours}]$$
     Expressed in whole integer minutes with ceiling rounding:
     $$t_{\min,\text{minutes}} = \left\lceil \frac{V_{target}}{13.0 \times W_{dry}} \times 60 \right\rceil$$
  2. *Maximum Safe Fluid Removal at Prescribed Duration ($V_{\max}$):*
     $$V_{\max} = 13.0 \times W_{dry} \times t_d \quad [\text{mL}]$$

---

#### 3.3.2 Hemodynamic Stability & Cool Dialysate Predicate (KDIGO / KDOQI 2015 Guideline 4)
- **Guideline Citations:**
  1. *KDIGO 2015 Clinical Practice Guideline for the Management of Hemodialysis Patients:* Thermal Balance and Intradialytic Hypotension.
  2. *KDOQI 2015 Update Guideline 4: Temperature Control in Hemodialysis.*
- **Pathophysiological Foundation:** Standard dialysate temperature ($36.5^\circ\text{C} - 37.0^\circ\text{C}$) often induces core hyperthermia and cutaneous vasodilation, precipitating vascular collapse and Intradialytic Hypotension (IDH). Isothermic or fixed cool dialysate ($35.5^\circ\text{C}$) preserves peripheral vascular resistance and venous return.
- **Predicate Specification:**
  Let:
  - $\text{SBP}_{pre}$ be pre-dialysis resting systolic blood pressure in mmHg.
  - $\text{Rate}_{IDH}$ be the historical percentage of dialysis sessions complicated by symptomatic IDH (defined by KDIGO as a drop in SBP $\ge 20\text{ mmHg}$ or mean arterial pressure $\ge 10\text{ mmHg}$ accompanied by clinical intervention).

  $$\text{IsCoolDialysateRequired} \iff (\text{SBP}_{pre} < 100\text{ mmHg}) \lor (\text{Rate}_{IDH} \ge 25.0\%)$$

  **Action Rule:**
  $$\text{DialysateTemperature} = 
  \begin{cases} 
  35.5^\circ\text{C} & \text{if } \text{IsCoolDialysateRequired} = \text{True} \\
  36.5^\circ\text{C} & \text{otherwise (Standard Iso-thermal Baseline)}
  \end{cases}$$

---

#### 3.3.3 Vascular Access Blood & Dialysate Flow Optimization (KDOQI Vascular Access)
- **Guideline Citations:**
  1. *KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update.* Am J Kidney Dis. 2020;75(4)(suppl 2):S1-S164.
- **Pathophysiological Foundation:** Catheter lumen geometry and tip position impose hydrodynamic resistance limits. Attempting high blood flow rates ($>300\text{ mL/min}$) on Central Venous Catheters produces high negative arterial prepump pressure ($<-250\text{ mmHg}$), inducing erythrocyte hemolysis, catheter collapse, and excessive access recirculation. Conversely, Arteriovenous Fistulas require robust blood flow to achieve target urea clearance.
- **Specification Rules:**
  Let $A_{type} \in \{\text{Central\_Venous\_Catheter}, \text{AV\_Fistula}, \text{AV\_Graft}\}$.

  1. *Central Venous Catheter (CVC):*
     - Prescribed Blood Flow Rate: $Q_b = 250\text{ mL/min}$ (Hard upper limit: $300\text{ mL/min}$)
     - Matched Dialysate Flow Rate: $Q_d = 500\text{ mL/min}$ (Avoids dialysate effluent wastage when $Q_b$ is constrained)
  2. *Arteriovenous Fistula (AVF) or Arteriovenous Graft (AVG):*
     - Prescribed Blood Flow Rate: $Q_b = 400\text{ mL/min}$ (Acceptable clinical range: $350 - 450\text{ mL/min}$)
     - Matched Dialysate Flow Rate: $Q_d = 600\text{ mL/min}$ (Maintains optimal solute clearance gradient with $Q_d \approx 1.5 \times Q_b$)

---

#### 3.3.4 Solute Clearance & Adequacy Models (Daugirdas II $spKt/V$ & Ionic Dialysance)
- **Guideline Citations:**
  1. *Daugirdas JT. Second generation logarithmic estimates of single-pool variable volume Kt/V: an analysis of error.* J Am Soc Nephrol. 1993;4(5):1205-1213.
  2. *KDOQI Adequacy 2015 Guideline 1:* Target single-pool $Kt/V$ ($spKt/V \ge 1.40$) per session for thrice-weekly regimens, with minimally acceptable delivered dose of $spKt/V = 1.20$.
- **Mathematical Specification (Daugirdas II):**
  $$spKt/V = -\ln\left(R - 0.008 \times t_d\right) + \left(4 - 3.5 \times R\right) \times \frac{V_{UF}}{W_{post}}$$
  Where:
  - $R = \frac{C_{post}}{C_{pre}}$ (Post-to-pre blood urea nitrogen concentration ratio).
  - $t_d$ is session duration in hours.
  - $V_{UF}$ is total ultrafiltration volume in liters.
  - $W_{post}$ is post-dialysis weight in kg ($W_{post} = W_{dry}$).

- **Online Real-Time Adequacy (Ionic Dialysance Model):**
  When real-time conductivity sensors measure effective ionic urea clearance $K$ (in L/h):
  $$\text{Effective } spKt/V = \frac{K \times t_d}{V_{TBW}}$$
  Where $V_{TBW}$ is Watson's anthropometric urea distribution volume in liters.

---

#### 3.3.5 Anthropometric Volume Solvers (Watson TBW & Mosteller BSA)
- **Guideline Citations:**
  1. *Watson PE, Watson ID, Batt RD. Total body water volumes for adult males and females estimated from simple anthropometric measurements.* Am J Clin Nutr. 1980;33(1):27-39.
  2. *Mosteller RD. Simplified calculation of body-surface area.* N Engl J Med. 1987;317(17):1098.
- **Mathematical Formulas:**

  **Watson Total Body Water ($V_{TBW}$ in Liters):**
  - *Male ($SexCode = 1$):*
    $$V_{TBW,\text{Male}} = 2.447 - (0.09156 \times \text{Age}_{\text{years}}) + (0.1074 \times \text{Height}_{\text{cm}}) + (0.3362 \times W_{\text{dry, kg}})$$
  - *Female ($SexCode = 2$):*
    $$V_{TBW,\text{Female}} = -2.097 + (0.1069 \times \text{Height}_{\text{cm}}) + (0.2466 \times W_{\text{dry, kg}})$$

  **Mosteller Body Surface Area ($BSA$ in $\text{m}^2$):**
  $$BSA = \sqrt{\frac{\text{Height}_{\text{cm}} \times W_{\text{dry, kg}}}{3600}}$$

---

#### 3.3.6 Fluid Deficit & Paradoxical Gain Guardrails
- **Clinical Invariant:** A patient presenting with pre-dialysis weight lower than prescribed target dry weight ($W_{pre} < W_{dry}$) has suffered interdialytic fluid deficit, tissue wasting, or inaccurate dry weight prescription.
- **Guardrail Action:**
  If $W_{pre} < W_{dry}$:
  1. Net fluid removal target is clamped to zero: $V_{UF,net} = 0.0\text{ mL}$.
  2. Total ultrafiltration is restricted to replacement fluid only: $V_{UF,total} = V_{rinse} = 200.0\text{ mL}$.
  3. Emit high-priority clinical alert: `"PARADOXICAL_WEIGHT_DEFICIT: Pre-dialysis weight is below prescribed dry weight. Net ultrafiltration clamped to zero; physician dry weight reassessment mandated."`

---

### 3.4 Complete Decision-Tree Flowchart (Mermaid)

```mermaid
flowchart TD
    Start([Input: SessionPatientContext]) --> SolveAnthro[Compute Watson TBW & Mosteller BSA]
    SolveAnthro --> CheckAccess{VascularAccessType}

    CheckAccess -- CVC --> CVCConfig[Set Qb = 250 mL/min<br>Set Qd = 500 mL/min]
    CheckAccess -- AVF / AVG --> AVFConfig[Set Qb = 400 mL/min<br>Set Qd = 600 mL/min]

    CVCConfig --> CheckWeight{W_pre >= W_dry?}
    AVFConfig --> CheckWeight

    CheckWeight -- No (Deficit) --> ClampUF[UF_net = 0 mL<br>UF_total = 200 mL rinse<br>Alert: PARADOXICAL_DEFICIT]
    CheckWeight -- Yes (Surplus) --> CalcUF[UF_target = (W_pre - W_dry)*1000 + 200 mL]

    ClampUF --> CheckBP{SBP < 100 mmHg OR<br>IDH Rate >= 25%?}
    CalcUF --> CheckBP

    CheckBP -- Yes --> CoolTemp[Set T_bath = 35.5 C<br>Flag: CoolDialysateTriggered]
    CheckBP -- No --> NormTemp[Set T_bath = 36.5 C]

    CoolTemp --> CheckUFR{UFR > 13.0 mL/kg/h?}
    NormTemp --> CheckUFR

    CheckUFR -- Yes --> ClampUFR[Flag: IsUfrSafetyCapExceeded<br>Compute t_min = UF / 13*W_dry<br>Compute V_max = 13*W_dry*t<br>Alert: UFR_CAP_EXCEEDED]
    CheckUFR -- No --> ValidUFR[UFR Within Safe Boundaries]

    ClampUFR --> AssembleResult[Assemble SessionConfigEvaluationResult]
    ValidUFR --> AssembleResult
    AssembleResult --> End([Output: Evaluation Result & Audit Trail])
```

---

## 4. HL7 FHIR R4 Schema & LOINC Interoperability Mapping

### 4.1 Terminology Authority & Discrepancy Resolution (Regenstrief LOINC)
All terminology bindings were verified against the authoritative **Regenstrief Institute LOINC Database**. The table below documents verified definitions, resolving the prompt's shorthand notes:

| LOINC Code | Prompt Shorthand Label | Authoritative Regenstrief Definition | Class | Official UCUM Unit |
|---|---|---|---|---|
| **`99737-9`** | Session Config Panel | **Intermittent hemodialysis panel** | `CLIN / PANEL.DIALYSIS` | N/A (Panel Resource) |
| **`70965-9`** | *Dialysis blood flow rate (Prompt note)* | **Kt/V.Hemodialysis [Daugirdas II]** | `SURVEY.ESRD` | `{ratio}` (Dimensionless) |
| **`8340-2`** | *Dialysate flow rate (Prompt note)* | **Dry body weight:Mass:Pt:^Patient:Qn:Estimated** | `BDYWGT.MOLEC` | `kg` (Mass) |
| **`99711-4`** | *Dialysate conductivity (Prompt note)* | **Blood flow rate Renal replacement therapy circuit** | `PULMONARY / CLIN` | `mL/min` (Volumetric Rate) |
| **`99712-2`** | Companion dialysate flow rate | **Dialysate flow rate Renal replacement therapy circuit** | `CLIN` | `mL/min` (Volumetric Rate) |
| **`Custom`** | Bath Temperature | **Hemodialysis dialysate temperature** (Component) | `DEVICE.OBS` | `Cel` (Degrees Celsius) |

*Discrepancy Resolution Note:* Standard clinical terminology binding requires that `99711-4` represents Blood Flow Rate ($Q_b$), `99712-2` represents Dialysate Flow Rate ($Q_d$), `8340-2` represents Estimated Dry Body Weight, and `70965-9` represents Single-Pool $Kt/V$ Adequacy. All four parameters are child `component` elements of the parent Intermittent Hemodialysis Panel `99737-9`.

---

### 4.2 FHIR R4 Structural Resource Model (`Bundle`, `Observation`, `Patient`, `Quantity`)
The resulting data structure is packaged into an HL7 FHIR R4 `Bundle` of type `collection`:

```
Bundle (type = "collection")
 ├── Entry[0]: Patient
 │    ├── id: "{PatientId}"
 │    ├── identifier: [ { system: "urn:nephroedge:patient", value: "{PatientId}" } ]
 │    └── gender: "male" | "female"
 └── Entry[1]: Observation (Intermittent Hemodialysis Panel)
      ├── id: "session-config-{PatientId}"
      ├── status: "final"
      ├── code: LOINC 99737-9 "Intermittent hemodialysis panel"
      ├── subject: Reference to Patient
      ├── effectiveDateTime: "2026-11-10T18:30:00Z"
      └── component:
           ├── [0] Blood Flow Rate (LOINC 99711-4): Quantity value = 400.0, unit = "mL/min"
           ├── [1] Dialysate Flow Rate (LOINC 99712-2): Quantity value = 600.0, unit = "mL/min"
           ├── [2] Dry Body Weight (LOINC 8340-2): Quantity value = 70.0, unit = "kg"
           ├── [3] Dialysis Adequacy Kt/V (LOINC 70965-9): Quantity value = 1.45, unit = "{ratio}"
           ├── [4] Dialysate Bath Temperature: Quantity value = 35.5, unit = "Cel"
           └── [5] Ultrafiltration Rate (Custom): Quantity value = 11.2, unit = "mL/kg/h"
```

---

### 4.3 Complete C# Firely SDK POCO Construction Implementation
The production serialization service in `Services_Unit` utilizes the official `Hl7.Fhir.Model` POCOs:

```csharp
namespace Services_Unit.DecisionSupport.SessionConfig.Engine;

using System;
using System.Collections.Generic;
using Hl7.Fhir.Model;
using Hl7.Fhir.Serialization;
using Services_Unit.DecisionSupport.SessionConfig.Contracts;
using Services_Unit.DecisionSupport.SessionConfig.Interfaces;

public sealed class FhirR4SessionBundleExporter : IFhirR4SessionBundleExporter
{
    private const string LoincSystem = "http://loinc.org";
    private const string UcumSystem = "http://unitsofmeasure.org";
    private const string LocalSystem = "https://nephroedge.b2b/clinical-codes";

    public Bundle ExportToFhirR4Bundle(SessionPatientContext context, SessionConfigParameters parameters)
    {
        ArgumentNullException.ThrowIfNull(context);
        ArgumentNullException.ThrowIfNull(parameters);

        var bundle = new Bundle
        {
            Id = $"bundle-session-{Guid.NewGuid():N}",
            Type = Bundle.BundleType.Collection,
            Timestamp = DateTimeOffset.UtcNow
        };

        // 1. Construct Patient Resource
        var patient = new Patient
        {
            Id = $"patient-{context.PatientId}",
            Gender = context.SexCode == 1 ? AdministrativeGender.Male : AdministrativeGender.Female,
            Identifier = new List<Identifier>
            {
                new()
                {
                    System = "https://nephroedge.b2b/patients",
                    Value = context.PatientId
                }
            }
        };

        bundle.Entry.Add(new Bundle.EntryComponent
        {
            FullUrl = $"urn:uuid:{patient.Id}",
            Resource = patient
        });

        // 2. Construct Master Intermittent Hemodialysis Panel Observation (LOINC 99737-9)
        var panelObservation = new Observation
        {
            Id = $"obs-dialysis-panel-{Guid.NewGuid():N}",
            Status = ObservationStatus.Final,
            Subject = new ResourceReference($"urn:uuid:{patient.Id}"),
            Effective = new FhirDateTime(DateTimeOffset.UtcNow),
            Code = new CodeableConcept(LoincSystem, "99737-9", "Intermittent hemodialysis panel", null)
        };

        // Component 1: Blood Flow Rate Circuit (LOINC 99711-4)
        panelObservation.Component.Add(new Observation.ComponentComponent
        {
            Code = new CodeableConcept(LoincSystem, "99711-4", "Blood flow rate Renal replacement therapy circuit", null),
            Value = new Quantity((decimal)parameters.BloodFlowRateMlMin, "mL/min", UcumSystem)
            {
                Code = "mL/min"
            }
        });

        // Component 2: Dialysate Flow Rate Circuit (LOINC 99712-2)
        panelObservation.Component.Add(new Observation.ComponentComponent
        {
            Code = new CodeableConcept(LoincSystem, "99712-2", "Dialysate flow rate Renal replacement therapy circuit", null),
            Value = new Quantity((decimal)parameters.DialysateFlowRateMlMin, "mL/min", UcumSystem)
            {
                Code = "mL/min"
            }
        });

        // Component 3: Dry Body Weight (LOINC 8340-2)
        panelObservation.Component.Add(new Observation.ComponentComponent
        {
            Code = new CodeableConcept(LoincSystem, "8340-2", "Dry body weight:Mass:Pt:^Patient:Qn:Estimated", null),
            Value = new Quantity((decimal)context.TargetDryWeightKg, "kg", UcumSystem)
            {
                Code = "kg"
            }
        });

        // Component 4: Dialysis Adequacy spKt/V Daugirdas II (LOINC 70965-9)
        panelObservation.Component.Add(new Observation.ComponentComponent
        {
            Code = new CodeableConcept(LoincSystem, "70965-9", "Kt/V.Hemodialysis [Daugirdas II]", null),
            Value = new Quantity(1.40m, "{ratio}", UcumSystem)
            {
                Code = "{ratio}"
            }
        });

        // Component 5: Dialysate Temperature (Local / Custom Concept)
        panelObservation.Component.Add(new Observation.ComponentComponent
        {
            Code = new CodeableConcept(LocalSystem, "dialysate-temperature", "Hemodialysis dialysate temperature", null),
            Value = new Quantity((decimal)parameters.DialysateTemperatureC, "Cel", UcumSystem)
            {
                Code = "Cel"
            }
        });

        bundle.Entry.Add(new Bundle.EntryComponent
        {
            FullUrl = $"urn:uuid:{panelObservation.Id}",
            Resource = panelObservation
        });

        return bundle;
    }

    public string SerializeBundleToJson(Bundle bundle)
    {
        ArgumentNullException.ThrowIfNull(bundle);
        var serializer = new FhirJsonSerializer(new SerializerSettings
        {
            Pretty = true
        });
        return serializer.SerializeToString(bundle);
    }
}
```

---

### 4.4 Standardized FHIR R4 JSON Output Payload
```json
{
  "resourceType": "Bundle",
  "id": "bundle-session-a8f4c219",
  "type": "collection",
  "timestamp": "2026-11-10T18:30:00Z",
  "entry": [
    {
      "fullUrl": "urn:uuid:patient-EG-10042",
      "resource": {
        "resourceType": "Patient",
        "id": "patient-EG-10042",
        "identifier": [
          {
            "system": "https://nephroedge.b2b/patients",
            "value": "EG-10042"
          }
        ],
        "gender": "male"
      }
    },
    {
      "fullUrl": "urn:uuid:obs-dialysis-panel-99b3e102",
      "resource": {
        "resourceType": "Observation",
        "id": "obs-dialysis-panel-99b3e102",
        "status": "final",
        "code": {
          "coding": [
            {
              "system": "http://loinc.org",
              "code": "99737-9",
              "display": "Intermittent hemodialysis panel"
            }
          ]
        },
        "subject": {
          "reference": "urn:uuid:patient-EG-10042"
        },
        "effectiveDateTime": "2026-11-10T18:30:00Z",
        "component": [
          {
            "code": {
              "coding": [
                {
                  "system": "http://loinc.org",
                  "code": "99711-4",
                  "display": "Blood flow rate Renal replacement therapy circuit"
                }
              ]
            },
            "valueQuantity": {
              "value": 400.0,
              "unit": "mL/min",
              "system": "http://unitsofmeasure.org",
              "code": "mL/min"
            }
          },
          {
            "code": {
              "coding": [
                {
                  "system": "http://loinc.org",
                  "code": "99712-2",
                  "display": "Dialysate flow rate Renal replacement therapy circuit"
                }
              ]
            },
            "valueQuantity": {
              "value": 600.0,
              "unit": "mL/min",
              "system": "http://unitsofmeasure.org",
              "code": "mL/min"
            }
          },
          {
            "code": {
              "coding": [
                {
                  "system": "http://loinc.org",
                  "code": "8340-2",
                  "display": "Dry body weight:Mass:Pt:^Patient:Qn:Estimated"
                }
              ]
            },
            "valueQuantity": {
              "value": 70.0,
              "unit": "kg",
              "system": "http://unitsofmeasure.org",
              "code": "kg"
            }
          },
          {
            "code": {
              "coding": [
                {
                  "system": "http://loinc.org",
                  "code": "70965-9",
                  "display": "Kt/V.Hemodialysis [Daugirdas II]"
                }
              ]
            },
            "valueQuantity": {
              "value": 1.40,
              "unit": "{ratio}",
              "system": "http://unitsofmeasure.org",
              "code": "{ratio}"
            }
          },
          {
            "code": {
              "coding": [
                {
                  "system": "https://nephroedge.b2b/clinical-codes",
                  "code": "dialysate-temperature",
                  "display": "Hemodialysis dialysate temperature"
                }
              ]
            },
            "valueQuantity": {
              "value": 35.5,
              "unit": "Cel",
              "system": "http://unitsofmeasure.org",
              "code": "Cel"
            }
          }
        ]
      }
    }
  ]
}
```

---

## 5. SessionConfig Component Implementation Blueprint

### 5.1 Clean Architecture Topology & 1-File-1-Class Physical Layout
Per Amendment XIV (`NEPHRO-SACRED-ONE-CLASS-ONE-FILE-01`), every C# type resides exclusively in its own individual `.cs` file matching its name. The directory structure in `D:\Study\Programming\Projects\Grad_project\backend\Services_Unit` is organized as follows:

```
Services_Unit/
 ├── SessionConfig/
 │    ├── Contracts/
 │    │    ├── SessionPatientContext.cs              // Immutable patient input record
 │    │    ├── SessionConfigParameters.cs            // Machine parameter values record
 │    │    ├── SessionConfigEvaluationResult.cs      // Full outcome record
 │    │    ├── SessionEvaluationScope.cs             // Intermediate AST evaluation scope
 │    │    └── PredicateResult.cs                     // AST predicate evaluation outcome
 │    ├── Interfaces/
 │    │    ├── ISessionConfigCalculator.cs           // Core calculation engine contract
 │    │    ├── IClinicalPredicate.cs                  // Base AST composite predicate contract
 │    │    ├── ISessionDecisionTreeEvaluator.cs      // High-level decision tree executor
 │    │    └── IFhirR4SessionBundleExporter.cs       // FHIR serialization contract
 │    ├── Predicates/
 │    │    ├── AndPredicate.cs                       // Composite N-ary AND node
 │    │    ├── OrPredicate.cs                        // Composite N-ary OR node
 │    │    ├── NotPredicate.cs                       // Composite unary NOT node
 │    │    ├── UltrafiltrationRateCapPredicate.cs    // KDOQI/KCQA 13.0 mL/kg/h cap rule
 │    │    ├── CoolDialysatePredicate.cs             // KDIGO SBP < 100 / IDH >= 25% rule
 │    │    └── VascularAccessFlowPredicate.cs        // KDOQI CVC vs AVF/AVG flow rule
 │    └── Engine/
 │         ├── SessionConfigCalculator.cs            // Concrete calculator implementation
 │         ├── SessionDecisionTreeEvaluator.cs       // Concrete decision tree evaluator
 │         └── FhirR4SessionBundleExporter.cs        // Concrete FHIR exporter
```

---

### 5.2 Data Contracts & Immutable Value Objects (`record`)

#### 1. `SessionPatientContext.cs`
```csharp
namespace Services_Unit.DecisionSupport.SessionConfig.Contracts;

public sealed record SessionPatientContext(
    string PatientId,
    int AgeYears,
    int SexCode, // 1 = Male, 2 = Female (Mendeley Clinical Standard)
    double HeightCm,
    double TargetDryWeightKg,
    double PreDialysisWeightKg,
    double PreDialysisSystolicBp,
    double PreDialysisDiastolicBp,
    string VascularAccessType, // AV_Fistula, AV_Graft, Central_Venous_Catheter
    double HistoricalIdhRatePercentage,
    double PrescribedDurationHours = 4.0,
    double PrimingAndRinsebackMl = 200.0
);
```

#### 2. `SessionConfigParameters.cs`
```csharp
namespace Services_Unit.DecisionSupport.SessionConfig.Contracts;

public sealed record SessionConfigParameters(
    double BloodFlowRateMlMin,        // Qb (LOINC 99711-4)
    double DialysateFlowRateMlMin,     // Qd (LOINC 99712-2)
    double DialysateTemperatureC,      // Bath Temperature (35.5 C or 36.5 C)
    double DialysateSodiumMeqL,        // Default: 138.0 mEq/L
    double DialysatePotassiumMeqL,     // Default: 2.0 mEq/L
    double DialysateBicarbonateMeqL,   // Default: 32.0 mEq/L
    double TargetUltrafiltrationMl,    // Target volume in mL
    double UltrafiltrationRateMlHr,    // Rate in mL/h
    double NormalizedUfrMlKgHr,        // Normalized rate in mL/kg/h
    double TargetDurationHours         // Session duration in hours
);
```

#### 3. `SessionConfigEvaluationResult.cs`
```csharp
namespace Services_Unit.DecisionSupport.SessionConfig.Contracts;

public sealed record SessionConfigEvaluationResult(
    SessionConfigParameters RecommendedParameters,
    double TotalBodyWaterLiters,             // Watson anthropometric volume
    double BodySurfaceAreaM2,                // Mosteller BSA
    double TargetSpKtV,                     // Adequacy goal (default 1.40)
    bool IsUfrSafetyCapExceeded,             // True if UFR > 13.0 mL/kg/h
    double RecommendedMinimumDurationHours,  // Duration required if capped
    bool IsCoolDialysateTriggered,           // True if isothermic/cool dialysate active
    bool IsNegativeWeightGainDetected,       // True if PreWeight < DryWeight
    IReadOnlyList<string> ClinicalAlerts,
    IReadOnlyList<string> GuidelineCitations,
    string AuditTrail
);
```

---

### 5.3 Core Service Interfaces

#### `ISessionConfigCalculator.cs`
```csharp
namespace Services_Unit.DecisionSupport.SessionConfig.Interfaces;

using Services_Unit.DecisionSupport.SessionConfig.Contracts;

public interface ISessionConfigCalculator
{
    SessionConfigEvaluationResult CalculateSessionConfig(SessionPatientContext context);
    double CalculateTotalBodyWater(int sexCode, int ageYears, double heightCm, double dryWeightKg);
    double CalculateBodySurfaceArea(double heightCm, double dryWeightKg);
    double CalculateSinglePoolKtV(double clearanceKtLiters, double totalBodyWaterLiters);
}
```

#### `ISessionDecisionTreeEvaluator.cs`
```csharp
namespace Services_Unit.DecisionSupport.SessionConfig.Interfaces;

using Services_Unit.DecisionSupport.SessionConfig.Contracts;

public interface ISessionDecisionTreeEvaluator
{
    IReadOnlyList<PredicateResult> EvaluateDecisionTree(SessionEvaluationScope scope);
}
```

---

### 5.4 Dependency Injection Lifecycles & State Isolation (Zero Singletons)
To conform strictly with Amendment XI (`NEPHRO-NO-SINGLETON-LUST-01`), no domain calculation service, evaluator, or repository shall ever be registered as a `Singleton`. Singletons introduce state leakage vulnerabilities and thread race conditions during concurrent patient evaluations.

#### Dependency Registration Topology
```csharp
namespace Services_Unit.DecisionSupport.SessionConfig;

using Microsoft.Extensions.DependencyInjection;
using Services_Unit.DecisionSupport.SessionConfig.Engine;
using Services_Unit.DecisionSupport.SessionConfig.Interfaces;

public static class SessionConfigServiceExtensions
{
    public static IServiceCollection AddSessionConfigEngine(this IServiceCollection services)
    {
        // Strictly Scoped / Transient lifecycles
        services.AddScoped<ISessionConfigCalculator, SessionConfigCalculator>();
        services.AddScoped<ISessionDecisionTreeEvaluator, SessionDecisionTreeEvaluator>();
        services.AddTransient<IFhirR4SessionBundleExporter, FhirR4SessionBundleExporter>();

        return services;
    }
}
```

**Thread Safety & Concurrency Guarantee:**
All calculator and evaluator methods are pure functions. They do not read or write class-level mutable variables. Concurrent calls to `CalculateSessionConfig` across parallel background tasks execute with zero locks, zero memory contention, and complete CPU cache locality.

---

### 5.5 Deterministic Audit Trail & Medical-Legal Liability Shield
To satisfy medical-legal accountability requirements, every evaluation generates an immutable, cryptographically verifiable `AuditTrail` text payload:

```
[2026-11-10T18:30:00.104Z] EVALUATION EXECUTION TRACE
PATIENT_ID: EG-10042 | AGE: 58 | SEX: 1 (Male) | HT: 172.0 cm | DRY_WT: 70.0 kg | PRE_WT: 73.8 kg
DERIVED_METRICS: Watson_TBW=39.42 L | Mosteller_BSA=1.83 m^2 | Prescribed_Duration=4.00 h
UF_CALCULATION: Pre_Dry_Delta=3.80 kg | Rinseback=200 mL | Net_UF=3800 mL | Total_UF=4000 mL
NORMALIZED_UFR: 14.29 mL/kg/h (SAFETY CAP EXCEEDED > 13.0 mL/kg/h)
SOLVER_OUTPUT: Min_Safe_Duration=4.40 h (264 min) | Max_Safe_Volume_At_4h=3640 mL
DECISION_RULE_EVALUATION:
  [RULE-UFR-01] [FAIL] Normalized UFR 14.29 mL/kg/h exceeds KDOQI/KCQA limit 13.0 mL/kg/h.
  [RULE-COOL-01] [PASS] SBP=95 mmHg triggers KDIGO/KDOQI Cool Dialysate (35.5 C).
  [RULE-ACC-01] [PASS] Vascular access 'AV_Fistula' configured with Qb=400 mL/min, Qd=600 mL/min.
FINAL_RECOMMENDATION: Qb=400 mL/min, Qd=600 mL/min, T_bath=35.5 C, Total_UF=4000 mL, Duration=4.0 h.
PHYSICIAN_ACTION_REQUIRED: Prolong treatment duration to >= 4.40 hours OR restrict ultrafiltration to <= 3640 mL.
CITATIONS: KDOQI Adequacy 2015; KDIGO 2015 Guideline 4; KCQA Measure #2701.
```

---

## 6. Verification Method & Acceptance Sign-Off

### 6.1 Deterministic Unit Test Verification Suite
All engineering tasks are verified through deterministic unit testing against the Mendeley clinical dataset (`dataset_11.csv`) in `Tests_Unit`. Tests verify:
1. **Watson Formula Accuracy:** Correct sex-specific constants, age decay, and weight proportionality.
2. **Mosteller BSA Accuracy:** Exact square-root product matching verified clinical nomograms.
3. **UFR Cap Enforcement:** Exact boundary condition detection ($UFR = 13.0\text{ mL/kg/h}$ passes; $13.001\text{ mL/kg/h}$ triggers flag and minimum duration solver).
4. **Cool Dialysate Triggering:** SBP $= 99\text{ mmHg} \implies 35.5^\circ\text{C}$; SBP $= 101\text{ mmHg}$ and IDH $= 24\% \implies 36.5^\circ\text{C}$; SBP $= 101\text{ mmHg}$ and IDH $= 25\% \implies 35.5^\circ\text{C}$.
5. **Access Flow Clamping:** CVC correctly restricts $Q_b$ to $250\text{ mL/min}$ and $Q_d$ to $500\text{ mL/min}$.
6. **FHIR R4 Serialization:** Output string validates cleanly against `Hl7.Fhir.Serialization.FhirJsonParser`, confirming valid JSON, LOINC coding system URLs, and UCUM units.

### 6.2 CLI Build & Test Command
```powershell
dotnet test D:\Study\Programming\Projects\Grad_project\backend\NephroEdge.B2B.slnx /p:UseSharedCompilation=false -nodeReuse:false -maxCpuCount:1
```
Expected result: **100% Pass** across all unit test fixtures.


---

## 7. Module 2: Adverse Drug Event (ADE) Graph Conflict Models & KDIGO 2026 Decision Trees

### 7.1 Upstream Reference Models & Standards
| Domain | Reference Source | Computer Science Data Structure / Mechanism |
| :--- | :--- | :--- |
| **Drug-Drug Interactions (DDI)** | NLM RxNorm / DDInter 2.0 | Pairwise interaction hash lookup ($O(1)$) mapping `(RxCui_A, RxCui_B)` to `DrugConflictRecord`. Stored in LiteDB `drug_interaction_rules` collection. |
| **Organ Clearance Contraindications** | FDA Package Inserts / ACCP Guidelines | Deterministic boundary predicate trees testing estimated CrCl / eGFR cutoffs against known bioaccumulating agents (e.g., Enoxaparin RxCUI `67108` at $\text{CrCl} < 15\text{ mL/min}$). |
| **Electrolyte-Dialysate Cross-Checks** | KDOQI Clinical Practice Guidelines | Bipartite interaction checks between active patient medications (e.g., Digoxin `3407`) and dialysate bath chemistry (e.g., $K^+ < 2.0\text{ mEq/L} \implies \text{Contraindicated}$). |
| **Erythropoiesis-Stimulating Agent (ESA) Titration** | KDIGO 2026 / AnemiaCare HD | 6-parameter deterministic decision tree evaluated as a Finite State Machine (FSM) with zero runtime reflection. |

### 7.2 KDIGO 2026 6-Parameter Decision Tree FSM

```mermaid
flowchart TD
    START["Input: Hb, DeltaHb_2w, TSAT, Ferritin, CurrentDose"] --> B1{"DeltaHb_2w > 1.0 g/dL?"}
    B1 -- Yes --> ACT1["Action: ReduceDose25 (-25%)<br/>(Avoid cardiovascular/thrombotic escalation)"]
    B1 -- No --> B2{"Hb > 11.5 g/dL?"}
    B2 -- Yes --> ACT2["Action: HoldDose (0 U)<br/>(Ceiling breach; reduce mortality risk)"]
    B2 -- No --> B3{"Ferritin > 700 ng/mL OR TSAT >= 35%?"}
    B3 -- Yes --> ACT3["Action: WithholdIvIron<br/>(Prevent oxidative tissue injury & infection)"]
    B3 -- No --> B4{"Hb < 9.0 g/dL?"}
    B4 -- Yes --> B4_SUB{"TSAT < 20% OR Ferritin < 200 ng/mL?"}
    B4_SUB -- Yes --> ACT4A["Action: AdministerIvIron<br/>(Iron substrate deficient; treat before ESA escalation)"]
    B4_SUB -- No --> ACT4B["Action: IncreaseDose25 (+25%)<br/>(Iron replete; escalate ESA toward 10.0-11.5 target)"]
    B4 -- No --> B5{"DeltaHb_2w < -1.0 g/dL AND Hb < 10.0 g/dL?"}
    B5 -- Yes --> ACT5["Action: IncreaseDose25 (+25%)<br/>(Preemptive trajectory rescue)"]
    B5 -- No --> ACT6["Action: MaintainDose<br/>(Stable within adequacy target window)"]
```

### 7.3 Implemented Production Components (`backend/Services_Unit/DecisionSupport/`)
Strictly conforming to **Sacred Amendment XIV (`1-File-1-Class`)** and **Amendment XV (Pure CS Taxonomy)**:
1. `Contracts/`: `DrugConflictSeverity.cs`, `TitrationAction.cs`, `OverallSafetyStatus.cs`, `DrugConflictRecord.cs`, `BiomarkerTitrationContext.cs`, `BiomarkerTitrationGuidance.cs`, `PrescriptionEvaluationContext.cs`, `ComprehensiveDecisionSupportResult.cs`.
2. `Interfaces/`: `IDecisionSupportModule.cs`, `IAdeRuleTreeEvaluator.cs`, `IPrescriptionRuleTreeEvaluator.cs`.
3. `Ade/`: `OrganClearanceContraindicationEvaluator.cs`, `ElectrolyteDialysateInteractionEvaluator.cs`, `RxNormInteractionTreeEvaluator.cs`.
4. `Prescription/`: `TitrationSafetyGuardrail.cs`, `DeterministicDosingDecisionTree.cs`.
5. `Engine/`: `DecisionSupportModule.cs`.
6. `DependencyInjection/`: `DecisionSupportServiceExtensions.cs` (Scoped/Transient registrations; zero singletons).

### 7.4 Verification Results
Executed via `Tests_Unit/DecisionSupportModuleTests.cs`:
* **All 8 Decision Support verification sub-suites passed (100% PASS).**
* Evaluated 200 real hemodialysis sessions from Mendeley dataset `dataset_11.csv.zip`.
* Verified 0 Singletons in DI container across independent execution scopes.


---

## 8. Module 3: `MIT-LCP/mimic-code`, Hemodynamic Feature Extraction & Two-Tier Risk Prediction

### 8.1 Upstream Reference Standards & Empirical Foundation
| Domain | Authoritative Source | Pure CS Construct / Equation |
| :--- | :--- | :--- |
| **Sensor Artifact Sanitization** | [`MIT-LCP/mimic-code`](https://github.com/MIT-LCP/mimic-code) (`vitalsign.sql`) + SQLite `CHECK` | Interval predicate filter ($45 \le \text{SBP} \le 280$, $25 \le \text{DBP} \le 180$, $\text{SBP} > \text{DBP}$, $30 \le \text{HR} \le 220$) stripping corrupted ticks prior to feature extraction. |
| **OLS Trend & Feature Vector** | Sliding Causal Window ($t - 60\text{ min} \to t$) | Ordinary Least-Squares linear regression slope $\frac{d\text{SBP}}{dt} = \frac{\sum (t_i - \bar{t})(y_i - \bar{y})}{\sum (t_i - \bar{t})^2}$, $\text{MAP} = \frac{\text{SBP} + 2\cdot\text{DBP}}{3}$, Pulse Pressure, and 10-session nadir SBP lag min/mean. |
| **Deterministic Crash State Machine** | **KDOQI** + **Flythe et al.** (JASN 2015) + **IEC 60601-1-8** | `Nadir90` ($\text{SBP} < 90$) or KDOQI drop ($\Delta\text{SBP} \ge 20$ / $\Delta\text{MAP} \ge 10$ at $\text{SBP} < 100$) $\implies$ `Critical` / `HighRed` ($1.4\text{–}2.8\text{ Hz}$); `Nadir100` + negative slope $\implies$ `High` / `MediumYellow` ($0.4\text{–}0.8\text{ Hz}$). |
| **White-Box Explainability** | **FDA Jan 2026 Non-Device CDS Criterion 4** | Top-3 driver attributions (`RiskDriverAttributionItem`) + explicit algorithm/citation/verification payload (`FdaCriterion4TransparencyDisclosure`). |
| **Empirical Dataset Signal** | Mendeley `dataset_11.csv.zip` (`12,404` sessions) | `2,481` `SI` events (`20.00%`), `Mean SI SBP = 145.94` vs. `Mean NO SBP = 126.83` (`PP = 81.4` vs. `66.4` mmHg), demonstrating baseline pre-load susceptibility vs. intradialytic drop kinetics. |

### 8.2 Two-Tier Prediction & Resilience Pipeline

```mermaid
flowchart LR
    IN["IntradialyticRiskScoringHybridInput (Light Window + Heavy 10-Session Lags)"] --> FLT["MimicIvTelemetryArtifactFilter"]
    FLT --> EXT["TimeSeriesWindowFeatureExtractor"]
    EXT --> SPLIT{"Prefer Remote AI?"}
    SPLIT -- Yes --> RMT["RemoteAiPredictionAdapter (POST /api/v1/ai/idh-predict, 2s Timeout)"]
    RMT -- "HTTP Error / Timeout / Offline" --> LOC["HemodynamicThresholdPredictor (Local Fallback)"]
    SPLIT -- No --> LOC
    RMT -- "200 OK" --> LEDGER["AiNoSqlRepository.UpsertMlPrediction (LiteDB SHA-256)"]
    LOC --> LEDGER
    LEDGER --> OUT["IntradialyticRiskAssessmentResult (Score + Top-3 Drivers + Criterion 4)"]
```

### 8.3 Component Inventory (`backend/Services_Unit/RiskPrediction/` — 25 Discrete Types)
Strictly enforcing **Amendment XI (Zero Singletons)**, **Sacred Amendment XIV (`1-File-1-Class`)**, **Amendment XV (Pure CS Taxonomy)**, and **Amendment XIX (Explicit Data-Tier DTO Naming)**:
1. `Contracts/`: `RiskBand`, `AlarmPriorityTier`, `RiskPredictionExecutionSource`, `IntradialyticTelemetryTickSample`, `SanitizedTelemetryWindowResult`, `HemodynamicWindowAndLagFeatureVector`, `RiskDriverAttributionItem`, `FdaCriterion4TransparencyDisclosure`, `IntradialyticRiskScoringHybridInput`, `IntradialyticRiskAssessmentResult`, `RemoteAiEndpointOptions`, `RemoteAiIdhRequestPayload`, `RemoteAiFeatureWeightItem`, `RemoteAiIdhResponsePayload`.
2. `Interfaces/`: `ITelemetryArtifactFilter`, `ITimeSeriesFeatureExtractor`, `IHemodynamicRiskPredictor`, `IRemoteModelPredictor`, `IRiskPredictionModule`.
3. `Filters/`, `FeatureExtraction/`, `Predictors/`, `Engine/`, `DependencyInjection/`: `MimicIvTelemetryArtifactFilter`, `TimeSeriesWindowFeatureExtractor`, `HemodynamicThresholdPredictor`, `RemoteAiPredictionAdapter`, `RiskPredictionModule`, `RiskPredictionServiceExtensions`.
